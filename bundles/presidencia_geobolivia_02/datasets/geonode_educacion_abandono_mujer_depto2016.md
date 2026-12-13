---
type: "Dataset"
title: "Tasa de Abandono Educativo de Mujeres por Departamento 2016_ Bolivia"
description: "Este mapa muestra el porcentaje de estudiantes mujeres que desertaron algún grado educativo del total de alumnos matriculados en el mismo grado de educación, existe una reducción en la tasa en relación al año 2005, siete departamentos con bajos porcentajes. Fue elaborado por el Ministerio de Educac…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_educacion_abandono_mujer_depto2016"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_educacion_abandono_mujer_depto2016)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_educacion_abandono_mujer_depto2016/metadata.json"
    title: "Metadatos de geonode:educacion_abandono_mujer_depto2016 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_educacion_abandono_mujer_depto2016/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Tasa de Abandono Educativo de Mujeres por Departamento 2016_ Bolivia"
    alt_label:
      - "geonode:educacion_abandono_mujer_depto2016"
      - "geodatosbolivia_presidencia_geobolivia_geonode_educacion_abandono_mujer_depto2016"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_educacion_abandono_mujer_depto2016/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2012287
      sha256: "6b9866bd017e07803f4134d46a8869b0ef9d7464565fc32fa8a59090668d037b"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_educacion_abandono_mujer_depto2016/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4248610
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_educacion_abandono_mujer_depto2016/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 180753
      sha256: "0f6bcca1b9410f4615b9f31d10c14f5ebe0979204044bf671211e30c5b195e9b"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_educacion_abandono_mujer_depto2016/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_educacion_abandono_mujer_depto2016/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_educacion_abandono_mujer_depto2016/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# Tasa de Abandono Educativo de Mujeres por Departamento 2016_ Bolivia

Este mapa muestra el porcentaje de estudiantes mujeres que desertaron algún grado educativo del total de alumnos matriculados en el mismo grado de educación, existe una reducción en la tasa en relación al año 2005, siete departamentos con bajos porcentajes. Fue elaborado por el Ministerio de Educación con información del Sistema de Información Educativa (SIE).

## Ficha técnica

- **Capa original:** `geonode:educacion_abandono_mujer_depto2016`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_educacion_abandono_mujer_depto2016`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_educacion_abandono_mujer_depto2016)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_educacion_abandono_mujer_depto2016/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_educacion_abandono_mujer_depto2016) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_educacion_abandono_mujer_depto2016`).
[^metadata]: Metadatos de geonode:educacion_abandono_mujer_depto2016 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_educacion_abandono_mujer_depto2016/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_educacion_abandono_mujer_depto2016/datapackage.json`).
