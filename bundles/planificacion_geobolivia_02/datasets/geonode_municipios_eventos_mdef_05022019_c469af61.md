---
type: "Dataset"
title: "Municipios eventos MDEF 05/02/2019"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_eventos_mdef_05022019_c469af61"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_municipios_eventos_mdef_05022019_c469af61)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_eventos_mdef_05022019_c469af61/metadata.json"
    title: "Metadatos de geonode:municipios_eventos_mdef_05022019_c469af61 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_eventos_mdef_05022019_c469af61/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Municipios eventos MDEF 05/02/2019"
    alt_label:
      - "geonode:municipios_eventos_mdef_05022019_c469af61"
      - "geodatosbolivia_planificacion_geobolivia_geonode_municipios_eventos_mdef_05022019_c469af61"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_eventos_mdef_05022019_c469af61/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 942435
      sha256: "84888601579c2cc132958ecd1b399e3d2ccf409ff72daef6e4746620660e48fd"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_eventos_mdef_05022019_c469af61/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2013669
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_eventos_mdef_05022019_c469af61/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 86002
      sha256: "ff7468e68a0c3f89642e33ca0f3e0c77f5e800cda5ab072045bc58e84239168d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_eventos_mdef_05022019_c469af61/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_eventos_mdef_05022019_c469af61/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_eventos_mdef_05022019_c469af61/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.519522, -21.99021, -63.595361, -12.003533]
---

# Municipios eventos MDEF 05/02/2019

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:municipios_eventos_mdef_05022019_c469af61`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_municipios_eventos_mdef_05022019_c469af61`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_eventos_mdef_05022019_c469af61)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 21
- **Extensión WGS84:** `[-68.519522, -21.99021, -63.595361, -12.003533]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_eventos_mdef_05022019_c469af61/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_municipios_eventos_mdef_05022019_c469af61) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_eventos_mdef_05022019_c469af61`).
[^metadata]: Metadatos de geonode:municipios_eventos_mdef_05022019_c469af61 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_eventos_mdef_05022019_c469af61/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_eventos_mdef_05022019_c469af61/datapackage.json`).
