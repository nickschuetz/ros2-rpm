%global ros_distro       lyrical
%global pkg_name         rcl
%bcond fedora_fhs 0
%if %{with fedora_fhs}
# FHS layout for a possible Fedora main-repo build or reference impl (ADR 0012).
%global install_prefix   %{_prefix}
%else
# COPR default: upstream ROS 2 /opt convention.
%global install_prefix   /opt/ros/%{ros_distro}
%endif

Name:           ros-%{ros_distro}-rcl
Version:        10.4.6
Release:        1%{?dist}
Summary:        ROS 2 Lyrical rcl

License:        Apache-2.0
URL:            https://github.com/ros2-gbp/rcl-release
Source0:        https://github.com/ros2-gbp/rcl-release/archive/refs/tags/release/lyrical/rcl/10.4.6-1.tar.gz#/%{pkg_name}-%{version}.tar.gz


BuildRequires:  cmake
BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  libyaml
BuildRequires:  python3-devel
BuildRequires:  ros-lyrical-ament-cmake-gen-version-h
BuildRequires:  ros-lyrical-ament-cmake-ros
BuildRequires:  ros-lyrical-libyaml-vendor
BuildRequires:  ros-lyrical-rcl-interfaces
BuildRequires:  ros-lyrical-rcl-logging-interface
BuildRequires:  ros-lyrical-rcl-logging-spdlog
BuildRequires:  ros-lyrical-rcl-yaml-param-parser
BuildRequires:  ros-lyrical-rcutils
BuildRequires:  ros-lyrical-rmw-implementation
BuildRequires:  ros-lyrical-rosidl-runtime-c
BuildRequires:  ros-lyrical-service-msgs
BuildRequires:  ros-lyrical-tracetools
BuildRequires:  ros-lyrical-type-description-interfaces

Requires:       libyaml
Requires:       ros-lyrical-libyaml-vendor
Requires:       ros-lyrical-rcl-interfaces
Requires:       ros-lyrical-rcl-logging-interface
Requires:       ros-lyrical-rcl-logging-spdlog
Requires:       ros-lyrical-rcl-yaml-param-parser
Requires:       ros-lyrical-rcutils
Requires:       ros-lyrical-rmw
Requires:       ros-lyrical-rmw-implementation
Requires:       ros-lyrical-rosidl-runtime-c
Requires:       ros-lyrical-service-msgs
Requires:       ros-lyrical-tracetools
Requires:       ros-lyrical-type-description-interfaces

# Hide ROS libraries from the system solver under /opt; under FHS
# (--with fedora_fhs) normal auto-provides/requires apply.
%if %{without fedora_fhs}
%global __provides_exclude_from ^%{install_prefix}/.*$
%global __requires_exclude_from ^%{install_prefix}/.*$
%endif

%description
The ROS client library common implementation. This package contains an API
which builds on the ROS middleware API and is optionally built upon by the
other ROS client libraries.

%prep
%autosetup -p1 -n rcl-release-release-lyrical-rcl-10.4.6-1

%build
# Make our previously-installed ROS Python packages discoverable to CMake's
# execute_process invocations of python3.
export PYTHONPATH=%{install_prefix}/lib/python%{python3_version}/site-packages${PYTHONPATH:+:$PYTHONPATH}
%cmake \
    -DCMAKE_INSTALL_PREFIX=%{install_prefix} \
    -DAMENT_PREFIX_PATH=%{install_prefix} \
    -DCMAKE_PREFIX_PATH=%{install_prefix} \
    -DCMAKE_INSTALL_INCLUDEDIR=include \
    -DCMAKE_INSTALL_LIBDIR=lib \
    -DCMAKE_INSTALL_BINDIR=bin \
    -DCMAKE_INSTALL_DATADIR=share \
    -DCMAKE_INSTALL_SYSCONFDIR=etc \
    -DINCLUDE_INSTALL_DIR=%{install_prefix}/include \
    -DLIB_INSTALL_DIR=%{install_prefix}/lib \
    -DSYSCONF_INSTALL_DIR=%{install_prefix}/etc \
    -DSHARE_INSTALL_PREFIX=%{install_prefix}/share \
    -DSETUPTOOLS_DEB_LAYOUT=OFF -DBUILD_TESTING=OFF \
    -DRCL_LOGGING_IMPLEMENTATION=rcl_logging_spdlog
%cmake_build


%install
export PYTHONPATH=%{install_prefix}/lib/python%{python3_version}/site-packages${PYTHONPATH:+:$PYTHONPATH}
%cmake_install


%check
export PYTHONPATH=%{install_prefix}/lib/python%{python3_version}/site-packages${PYTHONPATH:+:$PYTHONPATH}
echo 'tests skipped (see CLAUDE.md / packages.yaml)'

%files
# (no LICENSE file in source tree; see package.xml <license>)
%doc CHANGELOG.rst
# TODO: review the file list against the build's "Installing:" log lines; the
# generator emits the conventional ament_cmake set but specific packages may
# need additions or trimming.
%{install_prefix}/share/%{pkg_name}/
# Sentinels: ament_index/resource_index/<index>/<pkg>. Glob covers
# packages/, package_run_dependencies/, parent_prefix_path/, and any
# member_of_group entries (rosidl_runtime_packages, etc.).
%{install_prefix}/share/ament_index/resource_index/*/%{pkg_name}
%{install_prefix}/include/%{pkg_name}/
%{install_prefix}/lib/lib%{pkg_name}.so*


%changelog
* Sun Dec 13 2026 Nick Schuetz <nschuetz@redhat.com> - 10.4.6-1
- Sync with upstream lyrical: 10.4.6.

* Tue Sep 29 2026 Nick Schuetz <nschuetz@redhat.com> - 10.4.5-1
- Sync with upstream lyrical: 10.4.5.

* Tue Jun 02 2026 Nick Schuetz <nschuetz@redhat.com> - 10.4.4-1
- Initial Fedora COPR build for ROS 2 Lyrical.
