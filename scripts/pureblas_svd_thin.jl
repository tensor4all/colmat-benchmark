#!/usr/bin/env julia
# PureBLAS.jl 1T thin SVD runner for suite `svd-thin-271` (Block B: f64, n=96/128, 1T).
#
# Uses the bit-identical seeded matrix generator as fbench (`fbench/src/shared.rs`
# `seed(n, n, 31)` + `fill_seeded`), the same time-based priming + reps timing loop
# (`fbench/src/timing.rs`: prepare outside clock, run inside clock, check after last rep),
# and PureBLAS.jl's in-place prepared-buffer `gesvd!(A, U, S, Vt; full_u=false, full_v=false)`
# alongside the convenience owning `gesvd!(A)` route.

using LinearAlgebra
using Printf
using PureBLAS

function median_val(xs::Vector{Float64})::Float64
    s = sort(xs)
    n = length(s)
    return isodd(n) ? s[(n + 1) ÷ 2] : 0.5 * (s[n ÷ 2] + s[n ÷ 2 + 1])
end

function fbench_seed(m::Int, n::Int, salt::Int)::UInt64
    s = UInt64(m) * UInt64(0x9E3779B9)
    s += UInt64(n) * UInt64(0x85EBCA6B)
    s += UInt64(salt) * UInt64(0xC2B2AE35)
    s += UInt64(0x5EED)
    return s
end

function fill_seeded_f64(n::Int)::Matrix{Float64}
    sd = fbench_seed(n, n, 31)
    state = (sd * UInt64(0x9E3779B97F4A7C15)) | UInt64(1)
    A = Matrix{Float64}(undef, n, n)
    scale = Float64(UInt64(1) << 53)
    @inbounds for idx in 1:(n * n)
        state ⊻= state << 13
        state ⊻= state >> 7
        state ⊻= state << 17
        u = Float64(state >> 11) / scale
        A[idx] = 2.0 * u - 1.0
    end
    return A
end

function check_svd_accuracy(A0::Matrix{Float64}, U::Matrix{Float64}, S::Vector{Float64}, Vt::Matrix{Float64})
    n = size(A0, 1)
    any(!isfinite, U) && error("non-finite U")
    any(!isfinite, S) && error("non-finite S")
    any(!isfinite, Vt) && error("non-finite Vt")
    for i in 1:(n - 1)
        S[i] >= S[i + 1] - 1e-12 || error("singular values not sorted descending at $i")
    end
    S[end] >= -1e-12 || error("negative singular value $(S[end])")
    recon = U * Diagonal(S) * Vt
    rel_err = norm(recon - A0) / max(norm(A0), 1e-30)
    u_err = norm(U' * U - I)
    v_err = norm(Vt * Vt' - I)
    tol = 1e-10 * n
    rel_err <= tol || error("reconstruction error $rel_err > $tol")
    u_err <= tol || error("U orthogonality error $u_err > $tol")
    v_err <= tol || error("Vt orthogonality error $v_err > $tol")
    return (rel_err, u_err, v_err)
end

function measure_inplace(A0::Matrix{Float64}, prime_ms::Int, reps::Int)
    n = size(A0, 1)
    work = similar(A0)
    U = Matrix{Float64}(undef, n, n)
    S = Vector{Float64}(undef, n)
    Vt = Matrix{Float64}(undef, n, n)

    prime_ns = UInt64(prime_ms) * UInt64(1_000_000)
    t_prime_start = time_ns()
    while (time_ns() - t_prime_start) < prime_ns
        copyto!(work, A0)
        PureBLAS.gesvd!(work, U, S, Vt; full_u=false, full_v=false)
    end

    samples_ms = Vector{Float64}(undef, reps)
    for r in 1:reps
        copyto!(work, A0)
        t0 = time_ns()
        PureBLAS.gesvd!(work, U, S, Vt; full_u=false, full_v=false)
        dt = time_ns() - t0
        samples_ms[r] = Float64(dt) / 1e6
    end
    check_svd_accuracy(A0, U, S, Vt)
    return samples_ms
end

function measure_owning(A0::Matrix{Float64}, prime_ms::Int, reps::Int)
    work = similar(A0)
    prime_ns = UInt64(prime_ms) * UInt64(1_000_000)
    t_prime_start = time_ns()
    local U, S, Vt
    while (time_ns() - t_prime_start) < prime_ns
        copyto!(work, A0)
        U, S, Vt = PureBLAS.gesvd!(work)
    end

    samples_ms = Vector{Float64}(undef, reps)
    for r in 1:reps
        copyto!(work, A0)
        t0 = time_ns()
        U, S, Vt = PureBLAS.gesvd!(work)
        dt = time_ns() - t0
        samples_ms[r] = Float64(dt) / 1e6
    end
    check_svd_accuracy(A0, U, S, Vt)
    return samples_ms
end

function parse_args(args)
    isempty(args) && error("usage: pureblas_svd_thin.jl <info|verify|run> [options]")
    cmd = args[1]
    opts = Dict{String, String}()
    i = 2
    while i <= length(args)
        tok = args[i]
        if startswith(tok, "--")
            i < length(args) || error("missing value for $tok")
            opts[tok[3:end]] = args[i + 1]
            i += 2
        else
            error("unexpected positional argument $tok")
        end
    end
    return cmd, opts
end

function main()
    PureBLAS.set_num_threads(1)
    BLAS.set_num_threads(1)
    cmd, opts = parse_args(ARGS)
    pb_ver = try
        string(pkgversion(PureBLAS))
    catch
        "unknown"
    end

    if cmd == "info"
        println("julia_version=$(VERSION)")
        println("pureblas_version=$(pb_ver)")
        println("julia_threads=$(Threads.nthreads())")
        println("blas_threads=$(BLAS.get_num_threads())")
        return
    elseif cmd == "verify"
        sizes = [parse(Int, strip(s)) for s in split(get(opts, "n", "96,128"), ",") if !isempty(strip(s))]
        for n in sizes
            A0 = fill_seeded_f64(n)
            work = copy(A0)
            U = Matrix{Float64}(undef, n, n)
            S = Vector{Float64}(undef, n)
            Vt = Matrix{Float64}(undef, n, n)
            PureBLAS.gesvd!(work, U, S, Vt; full_u=false, full_v=false)
            r1, u1, v1 = check_svd_accuracy(A0, U, S, Vt)
            work2 = copy(A0)
            U2, S2, Vt2 = PureBLAS.gesvd!(work2)
            r2, u2, v2 = check_svd_accuracy(A0, U2, S2, Vt2)
            @printf("verify ok n=%d pureblas_inplace rel=%.3e u=%.3e v=%.3e pureblas_owning rel=%.3e u=%.3e v=%.3e\n",
                    n, r1, u1, v1, r2, u2, v2)
        end
        println("all pureblas checks within tolerance")
        return
    elseif cmd == "run"
        n = parse(Int, opts["n"])
        prime_ms = parse(Int, get(opts, "prime-ms", "250"))
        reps = parse(Int, get(opts, "reps", "5"))
        stat = get(opts, "statistic", "median")
        stat in ("median", "best") || error("unsupported statistic $stat")
        out_tsv = opts["tsv"]

        A0 = fill_seeded_f64(n)
        s_in = measure_inplace(A0, prime_ms, reps)
        s_own = measure_owning(A0, prime_ms, reps)

        agg(xs) = stat == "median" ? median_val(xs) : minimum(xs)
        fmt_samples(xs) = "[" * join([@sprintf("%.6f", x) for x in xs], ", ") * "]"

        open(out_tsv, "w") do io
            println(io, "backend\tn\tthreads\tprime_ms\treps\tstatistic\ttime_ms\tstatus\tnote\tsamples_ms\tjulia_version\tpureblas_version")
            @printf(io, "pureblas\t%d\t1\t%d\t%d\t%s\t%.6f\tok\t\t%s\t%s\t%s\n",
                    n, prime_ms, reps, stat, agg(s_in), fmt_samples(s_in), string(VERSION), pb_ver)
            @printf(io, "pureblas-owning\t%d\t1\t%d\t%d\t%s\t%.6f\tok\tapi-inclusive\t%s\t%s\t%s\n",
                    n, prime_ms, reps, stat, agg(s_own), fmt_samples(s_own), string(VERSION), pb_ver)
        end
        return
    else
        error("unknown subcommand $cmd")
    end
end

main()
