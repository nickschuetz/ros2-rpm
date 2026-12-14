%global ros_distro       jazzy
%global pkg_name         rosidl_pycommon
%bcond fedora_fhs 0
%if %{with fedora_fhs}
# FHS layout for a possible Fedora main-repo build or reference impl (ADR 0012).
%global install_prefix   %{_prefix}
%else
# COPR default: upstream ROS 2 /opt convention.
%global install_prefix   /opt/ros/%{ros_distro}
%endif

Name:           ros-%{ros_distro}-rosidl-pycommon
Version:        4.6.11
Release:        1%{?dist}
Summary:        ROS 2 Jazzy rosidl_pycommon

License:        Apache-2.0
URL:            https://github.com/ros2/rosidl
Source0:        https://github.com/ros2/rosidl/archive/refs/tags/4.6.11.tar.gz#/%{pkg_name}-%{version}.tar.gz

BuildArch:      noarch

BuildRequires:  pyproject-rpm-macros
BuildRequires:  python3-devel
BuildRequires:  python3-pip
BuildRequires:  python3-setuptools
BuildRequires:  python3-wheel

Requires:       python3
Requires:       ros-jazzy-rosidl-parser

# Under /opt these libraries must not be exposed to the system dependency
# solver; under FHS (--with fedora_fhs) normal auto-provides/requires apply.
%if %{without fedora_fhs}
%global __provides_exclude_from ^%{install_prefix}/.*$
%global __requires_exclude_from ^%{install_prefix}/.*$
%endif

%description
Common Python functions used by rosidl packages.

%prep
%autosetup -p1 -n rosidl-4.6.11

%generate_buildrequires
pushd rosidl_pycommon > /dev/null
%pyproject_buildrequires
popd > /dev/null


%build
pushd rosidl_pycommon > /dev/null
%pyproject_wheel
popd > /dev/null


%install
pushd rosidl_pycommon > /dev/null
%{python3} -m pip install \
    --root %{buildroot} \
    --prefix %{install_prefix} \
    --no-deps \
    --no-build-isolation \
    --no-warn-script-location \
    --disable-pip-version-check \
    %{_pyproject_wheeldir}/*.whl
popd > /dev/null


%check
pushd rosidl_pycommon > /dev/null
%pytest -v test || true
popd > /dev/null


%files
%license LICENSE
%doc rosidl_pycommon/CHANGELOG.rst
# TODO: review the file list, generator emits a permissive glob and you may
# need to enumerate explicit paths to avoid conflicts with sibling packages.
%{install_prefix}/lib/python%{python3_version}/site-packages/%{pkg_name}/
%{install_prefix}/lib/python%{python3_version}/site-packages/%{pkg_name}-%{version}.dist-info/
%{install_prefix}/share/ament_index/resource_index/packages/%{pkg_name}
%{install_prefix}/share/%{pkg_name}/

%changelog
* Sun Dec 13 2026 Nick Schuetz <nschuetz@redhat.com> - 4.6.11-1
- Sync with upstream jazzy: 4.6.11.

* Mon Nov 30 2026 Nick Schuetz <nschuetz@redhat.com> - 4.6.10-1
- Sync with upstream jazzy: 4.6.10.

* Thu Jun 25 2026 Nick Schuetz <nschuetz@redhat.com> - 4.6.9-1
- Sync with upstream jazzy: 4.6.9.

* Thu May 07 2026 Nick Schuetz <nschuetz@redhat.com> - 4.6.7-1
- Initial Fedora COPR build for ROS 2 Jazzy.
