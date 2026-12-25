program bench_pf
  use iso_fortran_env, only: real64, int64
  use ieee_arithmetic, only: ieee_is_finite
  use iso_c_binding, only: c_int
  implicit none
  interface
    subroutine set_blas_threads(t) bind(C,name='openblas_set_num_threads')
      import c_int
      integer(c_int), value :: t
    end subroutine
    function blas_threads() bind(C,name='openblas_get_num_threads') result(t)
      import c_int
      integer(c_int) :: t
    end function
  end interface
  character(2048) :: path, arg, dtype, smoke_arg, env_val, cpus_allowed
  integer :: n, unit, info, lw, rep, i, j, width, actual_threads, warmups, env_len, env_stat
  integer, allocatable :: iw(:)
  integer(int64) :: t0, t1, rate, prime_start, iterations(10)
  real(real64), allocatable :: ar(:,:), ref_r(:,:), wr(:), rw(:)
  complex(real64), allocatable :: az(:,:), ref_z(:,:), wz(:)
  real(real64) :: p, q(1), samples(10), sorted(10), temp, median, q25, q75, pr, pi
  real(real64) :: prime_s, sample_s
  complex(real64) :: zp, zq(1)
  logical :: smoke

  call get_command_argument(1, path)
  call get_command_argument(2, arg); read(arg, *) n
  call get_command_argument(3, dtype)
  if (command_argument_count() /= 4 .and. command_argument_count() /= 5) stop 16
  call get_command_argument(4, arg); read(arg, *) width
  if (width /= 1) stop 16
  smoke = .false.
  if (command_argument_count() == 5) then
    call get_command_argument(5, smoke_arg)
    if (trim(smoke_arg) /= '--smoke') stop 16
    smoke = .true.
  endif

  prime_s = 2.5_real64
  call get_environment_variable('PRIME_MS', env_val, env_len, env_stat)
  if (env_stat == 0 .and. env_len > 0) then
    read(env_val(1:env_len), *) prime_s
    prime_s = prime_s / 1000.0_real64
  endif

  sample_s = 0.5_real64
  call get_environment_variable('SAMPLE_MS', env_val, env_len, env_stat)
  if (env_stat == 0 .and. env_len > 0) then
    read(env_val(1:env_len), *) sample_s
    sample_s = sample_s / 1000.0_real64
  endif

  call read_cpus_allowed(cpus_allowed)
  call write_env_marker('AFFINITY_OUT', trim(cpus_allowed))

  call set_blas_threads(int(width, c_int))
  actual_threads = blas_threads()
  if (actual_threads /= width) stop 15

  allocate(iw(n), rw(max(1, n-1)))
  samples = 0; iterations = 0; pr = 0; pi = 0
  if (trim(dtype) == 'f64') then
    allocate(ar(n,n), ref_r(n,n))
    open(newunit=unit, file=trim(path), access='stream', form='unformatted', status='old', convert='little_endian')
    read(unit) ref_r; close(unit)
    ar = ref_r
    call dskpfa('L', 'P', n, ar, n, p, iw, q, -1, info)
    if (info /= 0) stop 10
    lw = max(1, int(q(1))); allocate(wr(lw))
  else
    if (trim(dtype) /= 'c64') stop 11
    allocate(az(n,n), ref_z(n,n))
    open(newunit=unit, file=trim(path), access='stream', form='unformatted', status='old', convert='little_endian')
    read(unit) ref_z; close(unit)
    az = ref_z
    call zskpfa('L', 'P', n, az, n, zp, iw, zq, -1, rw, info)
    if (info /= 0) stop 12
    lw = max(1, int(real(zq(1), real64))); allocate(wz(lw))
  endif

  call system_clock(count_rate=rate)
  if (smoke) then
    call run_once()
  else
    call system_clock(prime_start)
    warmups = 0
    do
      call run_once()
      warmups = warmups + 1
      call system_clock(t1)
      if (warmups >= 3 .and. real(t1 - prime_start, real64) >= prime_s * real(rate, real64)) exit
    enddo
    call write_env_marker('ACTIVE_START_MARKER', 'active')
    do rep = 1, 10
      call system_clock(t0)
      do
        call run_once()
        iterations(rep) = iterations(rep) + 1
        call system_clock(t1)
        if (real(t1 - t0, real64) >= sample_s * real(rate, real64)) exit
      enddo
      samples(rep) = real(t1 - t0, real64) / real(rate, real64) / real(iterations(rep), real64)
    enddo
    call write_env_marker('ACTIVE_END_MARKER', 'done')
  endif

  if (trim(dtype) == 'f64') then
    pr = p
  else
    pr = real(zp, real64); pi = aimag(zp)
  endif
  if (.not. ieee_is_finite(pr) .or. .not. ieee_is_finite(pi)) stop 14

  sorted = samples
  do i = 2, 10
    temp = sorted(i); j = i - 1
    do while (j >= 1)
      if (sorted(j) <= temp) exit
      sorted(j+1) = sorted(j); j = j - 1
    enddo
    sorted(j+1) = temp
  enddo
  median = (sorted(5) + sorted(6)) / 2
  q25 = sorted(3)
  q75 = sorted(8)

  write(*,'(A,I0,A,A,A,I0,A,I0,A,A,A,ES24.16E3,A,ES24.16E3,A,ES24.16E3,A,ES24.16E3,A,ES24.16E3,A)',advance='no') &
    '{"implementation":"fortran-pfapack","width_label":"1T","n":', n, ',"dtype":"', trim(dtype), &
    '","threads":', width, ',"blas_threads":', actual_threads, ',"cpus_allowed":"', trim(cpus_allowed), &
    '","median_seconds":', median, ',"q25_seconds":', q25, ',"q75_seconds":', q75, &
    ',"pf_re":', pr, ',"pf_im":', pi, ',"samples_seconds":['
  do i = 1, 10
    if (i > 1) write(*,'(A)',advance='no') ','
    write(*,'(ES24.16E3)',advance='no') samples(i)
  enddo
  write(*,'(A)',advance='no') '],"batch_iterations":['
  do i = 1, 10
    if (i > 1) write(*,'(A)',advance='no') ','
    write(*,'(I0)',advance='no') iterations(i)
  enddo
  write(*,'(A)',advance='no') '],"copy_included":true,'
  write(*,'(A)',advance='no') '"allocation_note":"caller matrices and optimal queried workspace preallocated; copy timed",'
  write(*,'(A)') '"runtime_lane":"fortran-openblas","f64_lanes":0,"c64_lanes":0}'
contains
  subroutine run_once()
    if (trim(dtype) == 'f64') then
      ar = ref_r
      call dskpfa('L', 'P', n, ar, n, p, iw, wr, lw, info)
    else
      az = ref_z
      call zskpfa('L', 'P', n, az, n, zp, iw, wz, lw, rw, info)
    endif
    if (info /= 0) stop 13
  end subroutine

  subroutine read_cpus_allowed(out_str)
    character(*), intent(out) :: out_str
    character(512) :: line
    integer :: u, ios, idx, k
    out_str = ''
    open(newunit=u, file='/proc/self/status', status='old', action='read', iostat=ios)
    if (ios /= 0) return
    do
      read(u, '(A)', iostat=ios) line
      if (ios /= 0) exit
      if (index(line, 'Cpus_allowed_list:') == 1) then
        idx = index(line, ':')
        do k = idx + 1, len_trim(line)
          if (line(k:k) == char(9)) line(k:k) = ' '
        enddo
        out_str = adjustl(line(idx+1:))
        exit
      endif
    enddo
    close(u)
  end subroutine

  subroutine write_env_marker(var_name, text)
    character(*), intent(in) :: var_name, text
    character(2048) :: p
    integer :: plen, pstat, u
    call get_environment_variable(var_name, p, plen, pstat)
    if (pstat == 0 .and. plen > 0) then
      open(newunit=u, file=p(1:plen), status='replace', action='write')
      write(u, '(A)') trim(text)
      close(u)
    endif
  end subroutine
end program
