---
type: "Dataset"
title: "Tasa de Abandono Educativo de Mujeres por Departamento 2005, Bolivia"
description: "Información geoespacial del porcentaje de estudiantes mujeres que desertaron algún grado educativo del total de alumnos matriculados en el mismo grado de educación, el de mayor porcentaje es el departamento de Pando, luego le siguen La Paz, Oruro y Potosí. Fue elaborado por el Ministerio de Educaci…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_educacion_abandono_mujer_depto2005_b15c169f"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_educacion_abandono_mujer_depto2005_b15c169f)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_educacion_abandono_mujer_depto2005_b15c169f/metadata.json"
    title: "Metadatos de geonode:educacion_abandono_mujer_depto2005_b15c169f en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_educacion_abandono_mujer_depto2005_b15c169f/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Tasa de Abandono Educativo de Mujeres por Departamento 2005, Bolivia"
    alt_label:
      - "geonode:educacion_abandono_mujer_depto2005_b15c169f"
      - "geodatosbolivia_planificacion_geobolivia_geonode_educacion_abandono_mujer_depto2005_b15c169f"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_educacion_abandono_mujer_depto2005_b15c169f/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1450454
      sha256: "8689137e275d3d3f4210576e13c9d56350ab240c77819b48622aa0215d1cd274"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_educacion_abandono_mujer_depto2005_b15c169f/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4248727
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_educacion_abandono_mujer_depto2005_b15c169f/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 180732
      sha256: "65a72b47ae6822821b05ec3066a921fe85b2d14bca53f6cdbdc981cd77d89a19"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_educacion_abandono_mujer_depto2005_b15c169f/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_educacion_abandono_mujer_depto2005_b15c169f/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_educacion_abandono_mujer_depto2005_b15c169f/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# Tasa de Abandono Educativo de Mujeres por Departamento 2005, Bolivia

Información geoespacial del porcentaje de estudiantes mujeres que desertaron algún grado educativo del total de alumnos matriculados en el mismo grado de educación, el de mayor porcentaje es el departamento de Pando, luego le siguen La Paz, Oruro y Potosí. Fue elaborado por el Ministerio de Educación con información del Sistema de Información Educativa (SIE).

## Ficha técnica

- **Capa original:** `geonode:educacion_abandono_mujer_depto2005_b15c169f`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_educacion_abandono_mujer_depto2005_b15c169f`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_educacion_abandono_mujer_depto2005_b15c169f)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_educacion_abandono_mujer_depto2005_b15c169f/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_educacion_abandono_mujer_depto2005_b15c169f) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_educacion_abandono_mujer_depto2005_b15c169f`).
[^metadata]: Metadatos de geonode:educacion_abandono_mujer_depto2005_b15c169f en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_educacion_abandono_mujer_depto2005_b15c169f/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_educacion_abandono_mujer_depto2005_b15c169f/datapackage.json`).
