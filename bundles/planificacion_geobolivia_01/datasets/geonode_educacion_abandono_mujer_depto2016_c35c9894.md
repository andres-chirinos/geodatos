---
type: "Dataset"
title: "Tasa de Abandono Educativo de Mujeres por Departamento 2016, Bolivia"
description: "Información geoespacial del porcentaje de estudiantes mujeres que desertaron algún grado educativo del total de alumnos matriculados en el mismo grado de educación, existe una reducción en la tasa en relación al año 2005, siete departamentos con bajos porcentajes. Fue elaborado por el Ministerio de…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_educacion_abandono_mujer_depto2016_c35c9894"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_educacion_abandono_mujer_depto2016_c35c9894)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_educacion_abandono_mujer_depto2016_c35c9894/metadata.json"
    title: "Metadatos de geonode:educacion_abandono_mujer_depto2016_c35c9894 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_educacion_abandono_mujer_depto2016_c35c9894/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Tasa de Abandono Educativo de Mujeres por Departamento 2016, Bolivia"
    alt_label:
      - "geonode:educacion_abandono_mujer_depto2016_c35c9894"
      - "geodatosbolivia_planificacion_geobolivia_geonode_educacion_abandono_mujer_depto2016_c35c9894"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_educacion_abandono_mujer_depto2016_c35c9894/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1450451
      sha256: "de2c86cd3b4fcef1c4338530943a03a86e2fd12566230495102cf93a635a8aef"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_educacion_abandono_mujer_depto2016_c35c9894/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4248727
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_educacion_abandono_mujer_depto2016_c35c9894/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 180753
      sha256: "0f6bcca1b9410f4615b9f31d10c14f5ebe0979204044bf671211e30c5b195e9b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_educacion_abandono_mujer_depto2016_c35c9894/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_educacion_abandono_mujer_depto2016_c35c9894/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_educacion_abandono_mujer_depto2016_c35c9894/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# Tasa de Abandono Educativo de Mujeres por Departamento 2016, Bolivia

Información geoespacial del porcentaje de estudiantes mujeres que desertaron algún grado educativo del total de alumnos matriculados en el mismo grado de educación, existe una reducción en la tasa en relación al año 2005, siete departamentos con bajos porcentajes. Fue elaborado por el Ministerio de Educación con información del Sistema de Información Educativa (SIE).

## Ficha técnica

- **Capa original:** `geonode:educacion_abandono_mujer_depto2016_c35c9894`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_educacion_abandono_mujer_depto2016_c35c9894`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_educacion_abandono_mujer_depto2016_c35c9894)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_educacion_abandono_mujer_depto2016_c35c9894/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_educacion_abandono_mujer_depto2016_c35c9894) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_educacion_abandono_mujer_depto2016_c35c9894`).
[^metadata]: Metadatos de geonode:educacion_abandono_mujer_depto2016_c35c9894 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_educacion_abandono_mujer_depto2016_c35c9894/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_educacion_abandono_mujer_depto2016_c35c9894/datapackage.json`).
