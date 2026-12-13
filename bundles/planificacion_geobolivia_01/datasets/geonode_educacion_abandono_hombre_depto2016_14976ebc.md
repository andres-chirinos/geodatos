---
type: "Dataset"
title: "Tasa de Abandono Educativo de Varones por Departamento 2016, Bolivia"
description: "Información geoespacial del porcentaje de estudiantes varones que desertaron algún grado educativo del total de alumnos matriculados en el mismo grado de educación, existe una reducción gradual en relación al año 2005, los departamentos de La Paz y Oruro presentan bajos porcentajes. Fue elaborado p…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_educacion_abandono_hombre_depto2016_14976ebc"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_educacion_abandono_hombre_depto2016_14976ebc)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_educacion_abandono_hombre_depto2016_14976ebc/metadata.json"
    title: "Metadatos de geonode:educacion_abandono_hombre_depto2016_14976ebc en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_educacion_abandono_hombre_depto2016_14976ebc/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Tasa de Abandono Educativo de Varones por Departamento 2016, Bolivia"
    alt_label:
      - "geonode:educacion_abandono_hombre_depto2016_14976ebc"
      - "geodatosbolivia_planificacion_geobolivia_geonode_educacion_abandono_hombre_depto2016_14976ebc"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_educacion_abandono_hombre_depto2016_14976ebc/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1450457
      sha256: "e9f615df210db3db1fdcd82a519fa499ccccb50069fbe4c57431bf994989804b"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_educacion_abandono_hombre_depto2016_14976ebc/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4248735
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_educacion_abandono_hombre_depto2016_14976ebc/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 180818
      sha256: "b5b5e90e9de4991d30bee31e0426d6ca7a29d656decafbe9d66ced9ebd26264a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_educacion_abandono_hombre_depto2016_14976ebc/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_educacion_abandono_hombre_depto2016_14976ebc/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_educacion_abandono_hombre_depto2016_14976ebc/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# Tasa de Abandono Educativo de Varones por Departamento 2016, Bolivia

Información geoespacial del porcentaje de estudiantes varones que desertaron algún grado educativo del total de alumnos matriculados en el mismo grado de educación, existe una reducción gradual en relación al año 2005, los departamentos de La Paz y Oruro presentan bajos porcentajes. Fue elaborado por el Ministerio de Educación con información del Sistema de Información Educativa (SIE).

## Ficha técnica

- **Capa original:** `geonode:educacion_abandono_hombre_depto2016_14976ebc`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_educacion_abandono_hombre_depto2016_14976ebc`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_educacion_abandono_hombre_depto2016_14976ebc)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_educacion_abandono_hombre_depto2016_14976ebc/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_educacion_abandono_hombre_depto2016_14976ebc) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_educacion_abandono_hombre_depto2016_14976ebc`).
[^metadata]: Metadatos de geonode:educacion_abandono_hombre_depto2016_14976ebc en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_educacion_abandono_hombre_depto2016_14976ebc/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_educacion_abandono_hombre_depto2016_14976ebc/datapackage.json`).
