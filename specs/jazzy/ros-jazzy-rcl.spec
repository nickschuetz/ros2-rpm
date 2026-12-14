%global ros_distro       jazzy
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
Version:        9.2.12
Release:        1%{?dist}
Summary:        ROS 2 Jazzy rcl

License:        Apache-2.0
URL:            https://github.com/ros2-gbp/rcl-release
Source0:        https://github.com/ros2-gbp/rcl-release/archive/refs/tags/release/jazzy/rcl/9.2.12-1.tar.gz#/%{pkg_name}-%{version}.tar.gz


BuildRequires:  cmake
BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  libyaml
BuildRequires:  python3-devel
BuildRequires:  ros-jazzy-ament-cmake-gen-version-h
BuildRequires:  ros-jazzy-ament-cmake-ros
BuildRequires:  ros-jazzy-libyaml-vendor
BuildRequires:  ros-jazzy-rcl-interfaces
BuildRequires:  ros-jazzy-rcl-logging-interface
BuildRequires:  ros-jazzy-rcl-logging-spdlog
BuildRequires:  ros-jazzy-rcl-yaml-param-parser
BuildRequires:  ros-jazzy-rcutils
BuildRequires:  ros-jazzy-rmw-implementation
BuildRequires:  ros-jazzy-rosidl-runtime-c
BuildRequires:  ros-jazzy-service-msgs
BuildRequires:  ros-jazzy-tracetools
BuildRequires:  ros-jazzy-type-description-interfaces

Requires:       libyaml
Requires:       ros-jazzy-libyaml-vendor
Requires:       ros-jazzy-rcl-interfaces
Requires:       ros-jazzy-rcl-logging-interface
Requires:       ros-jazzy-rcl-logging-spdlog
Requires:       ros-jazzy-rcl-yaml-param-parser
Requires:       ros-jazzy-rcutils
Requires:       ros-jazzy-rmw
Requires:       ros-jazzy-rmw-implementation
Requires:       ros-jazzy-rosidl-runtime-c
Requires:       ros-jazzy-service-msgs
Requires:       ros-jazzy-tracetools
Requires:       ros-jazzy-type-description-interfaces

# Under /opt these libraries must not be exposed to the system dependency
# solver; under FHS (--with fedora_fhs) normal auto-provides/requires apply.
%if %{without fedora_fhs}
%global __provides_exclude_from ^%{install_prefix}/.*$
%global __requires_exclude_from ^%{install_prefix}/.*$
%endif

%description
The ROS client library common implementation. This package contains an API
which builds on the ROS middleware API and is optionally built upon by the
other ROS client libraries.

%prep
%autosetup -p1 -n rcl-release-release-jazzy-rcl-9.2.12-1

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
    -DSETUPTOOLS_DEB_LAYOUT=OFF -DBUILD_TESTING=OFF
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
* Sun Dec 13 2026 Nick Schuetz <nschuetz@redhat.com> - 9.2.12-1
- Sync with upstream jazzy: 9.2.12.

* Thu Jun 25 2026 Nick Schuetz <nschuetz@redhat.com> - 9.2.11-1
- Sync with upstream jazzy: 9.2.11.

* Fri May 08 2026 Nick Schuetz <nschuetz@redhat.com> - 9.2.9-1
- Initial Fedora COPR build for ROS 2 Jazzy.
