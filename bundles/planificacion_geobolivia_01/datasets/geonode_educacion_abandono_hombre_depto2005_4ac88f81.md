---
type: "Dataset"
title: "Tasa de Abandono Educativo de Varones por Departamento 2005, Bolivia"
description: "Información geoespacial del porcentaje de estudiantes varones que desertaron algún grado educativo del total de alumnos matriculados en el mismo grado de educación, el departamento con mayor porcentaje es Pando, luego le siguen: La Paz, Oruro, Potosí, Cochabamba y Tarija. Fue elaborado por el Minis…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_educacion_abandono_hombre_depto2005_4ac88f81"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_educacion_abandono_hombre_depto2005_4ac88f81)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_educacion_abandono_hombre_depto2005_4ac88f81/metadata.json"
    title: "Metadatos de geonode:educacion_abandono_hombre_depto2005_4ac88f81 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_educacion_abandono_hombre_depto2005_4ac88f81/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Tasa de Abandono Educativo de Varones por Departamento 2005, Bolivia"
    alt_label:
      - "geonode:educacion_abandono_hombre_depto2005_4ac88f81"
      - "geodatosbolivia_planificacion_geobolivia_geonode_educacion_abandono_hombre_depto2005_4ac88f81"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_educacion_abandono_hombre_depto2005_4ac88f81/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1450448
      sha256: "021fc76a80381a94929f76bbc9239890b633e1d9e6df0a7510a277814ed3436e"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_educacion_abandono_hombre_depto2005_4ac88f81/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4248735
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_educacion_abandono_hombre_depto2005_4ac88f81/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 180253
      sha256: "f3bcd20309d559a5b07e07f6577944d2208987ad14f4b2cef8341620c9ae0acd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_educacion_abandono_hombre_depto2005_4ac88f81/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_educacion_abandono_hombre_depto2005_4ac88f81/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_educacion_abandono_hombre_depto2005_4ac88f81/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# Tasa de Abandono Educativo de Varones por Departamento 2005, Bolivia

Información geoespacial del porcentaje de estudiantes varones que desertaron algún grado educativo del total de alumnos matriculados en el mismo grado de educación, el departamento con mayor porcentaje es Pando, luego le siguen: La Paz, Oruro, Potosí, Cochabamba y Tarija. Fue elaborado por el Ministerio de Educación con información del Sistema de Información Educativa (SIE).

## Ficha técnica

- **Capa original:** `geonode:educacion_abandono_hombre_depto2005_4ac88f81`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_educacion_abandono_hombre_depto2005_4ac88f81`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_educacion_abandono_hombre_depto2005_4ac88f81)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_educacion_abandono_hombre_depto2005_4ac88f81/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_educacion_abandono_hombre_depto2005_4ac88f81) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_educacion_abandono_hombre_depto2005_4ac88f81`).
[^metadata]: Metadatos de geonode:educacion_abandono_hombre_depto2005_4ac88f81 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_educacion_abandono_hombre_depto2005_4ac88f81/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_educacion_abandono_hombre_depto2005_4ac88f81/datapackage.json`).
