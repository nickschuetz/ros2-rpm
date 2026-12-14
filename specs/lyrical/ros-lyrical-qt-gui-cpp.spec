%global ros_distro       lyrical
%global pkg_name         qt_gui_cpp
%bcond fedora_fhs 0
%if %{with fedora_fhs}
# FHS layout for a possible Fedora main-repo build or reference impl (ADR 0012).
%global install_prefix   %{_prefix}
%else
# COPR default: upstream ROS 2 /opt convention.
%global install_prefix   /opt/ros/%{ros_distro}
%endif

Name:           ros-%{ros_distro}-qt-gui-cpp
Version:        2.11.2
Release:        1%{?dist}
Summary:        ROS 2 Lyrical qt_gui_cpp

License:        BSD-3-Clause
URL:            http://ros.org/wiki/qt_gui_cpp
Source0:        https://github.com/ros2-gbp/qt_gui_core-release/archive/refs/tags/release/lyrical/qt_gui_cpp/2.11.2-1.tar.gz#/%{pkg_name}-%{version}.tar.gz


BuildRequires:  cmake
BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  pkgconfig
BuildRequires:  python3-devel
BuildRequires:  qt6-qtbase-devel
BuildRequires:  qt6-qtbase-gui
BuildRequires:  ros-lyrical-ament-cmake
BuildRequires:  ros-lyrical-pluginlib
BuildRequires:  ros-lyrical-python-qt-binding
BuildRequires:  tinyxml2-devel

Requires:       qt6-qtbase-devel
Requires:       qt6-qtbase-gui
Requires:       ros-lyrical-pluginlib
Requires:       ros-lyrical-qt-gui
Requires:       tinyxml2-devel

# Hide ROS libraries from the system solver under /opt; under FHS
# (--with fedora_fhs) normal auto-provides/requires apply.
%if %{without fedora_fhs}
%global __provides_exclude_from ^%{install_prefix}/.*$
%global __requires_exclude_from ^%{install_prefix}/.*$
%endif

%description
qt_gui_cpp provides the foundation for C++-bindings for qt_gui and creates
bindings for every generator available. At least one specific binding must
be available in order to use C++-plugins.

%prep
%autosetup -p1 -n qt_gui_core-release-release-lyrical-qt_gui_cpp-2.11.2-1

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
%{install_prefix}/lib/python%{python3_version}/site-packages/%{pkg_name}/
%{install_prefix}/lib/python%{python3_version}/site-packages/%{pkg_name}-%{version}-py%{python3_version}.egg-info/
%{install_prefix}/include/%{pkg_name}/
# Lyrical installs the C++ pluginlib module as lib/qt_gui_cpp.so (no "lib"
# prefix, unversioned); the sip binding ships inside the site-packages tree
# claimed above.
%{install_prefix}/lib/%{pkg_name}.so


%changelog
* Sun Dec 13 2026 Nick Schuetz <nschuetz@redhat.com> - 2.11.2-1
- Sync with upstream lyrical: 2.11.2.

* Thu Jun 25 2026 Nick Schuetz <nschuetz@redhat.com> - 2.11.1-1
- Sync with upstream lyrical: 2.11.1.

* Wed Jun 03 2026 Nick Schuetz <nschuetz@redhat.com> - 2.11.0-1
- Initial Fedora COPR build for ROS 2 Lyrical.
