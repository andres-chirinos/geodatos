---
type: "Dataset"
title: "Municipios afectados MDEF 07/02/2019"
description: "Capa geográfica publicada en el catálogo local de GeoBolivia."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_afectados_mdef_07022019_44b76098"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_municipios_afectados_mdef_07022019_44b76098)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_afectados_mdef_07022019_44b76098/metadata.json"
    title: "Metadatos de geonode:municipios_afectados_mdef_07022019_44b76098 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_afectados_mdef_07022019_44b76098/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Municipios afectados MDEF 07/02/2019"
    alt_label:
      - "geonode:municipios_afectados_mdef_07022019_44b76098"
      - "geodatosbolivia_planificacion_geobolivia_geonode_municipios_afectados_mdef_07022019_44b76098"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_afectados_mdef_07022019_44b76098/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1205846
      sha256: "79957a3c6fa74f8a779931dc0144699f6918eebcf641a8bf112af0cfd64c5b09"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_afectados_mdef_07022019_44b76098/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2577975
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_afectados_mdef_07022019_44b76098/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 113203
      sha256: "4e2966ce2b85cb2ab69c7ac20fcaa798689918f1b3a380c010ec55dffee31879"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_afectados_mdef_07022019_44b76098/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_afectados_mdef_07022019_44b76098/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_afectados_mdef_07022019_44b76098/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.088142, -22.56565, -63.340756, -12.003533]
---

# Municipios afectados MDEF 07/02/2019

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:municipios_afectados_mdef_07022019_44b76098`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_municipios_afectados_mdef_07022019_44b76098`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_afectados_mdef_07022019_44b76098)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 29
- **Extensión WGS84:** `[-68.088142, -22.56565, -63.340756, -12.003533]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_afectados_mdef_07022019_44b76098/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_municipios_afectados_mdef_07022019_44b76098) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_afectados_mdef_07022019_44b76098`).
[^metadata]: Metadatos de geonode:municipios_afectados_mdef_07022019_44b76098 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_afectados_mdef_07022019_44b76098/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_afectados_mdef_07022019_44b76098/datapackage.json`).
