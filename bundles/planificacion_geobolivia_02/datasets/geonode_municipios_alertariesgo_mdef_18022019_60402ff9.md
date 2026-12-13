---
type: "Dataset"
title: "Municipios alertariesgo MDEF 18/02/2019"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_alertariesgo_mdef_18022019_60402ff9"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_municipios_alertariesgo_mdef_18022019_60402ff9)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_alertariesgo_mdef_18022019_60402ff9/metadata.json"
    title: "Metadatos de geonode:municipios_alertariesgo_mdef_18022019_60402ff9 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_alertariesgo_mdef_18022019_60402ff9/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Municipios alertariesgo MDEF 18/02/2019"
    alt_label:
      - "geonode:municipios_alertariesgo_mdef_18022019_60402ff9"
      - "geodatosbolivia_planificacion_geobolivia_geonode_municipios_alertariesgo_mdef_18022019_60402ff9"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_alertariesgo_mdef_18022019_60402ff9/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2261870
      sha256: "dab3eda6226549192e46f76a0477be680faff90ffe3dacce7d38b0044d9f6bd5"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_alertariesgo_mdef_18022019_60402ff9/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6683999
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_alertariesgo_mdef_18022019_60402ff9/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 382120
      sha256: "4303e5dcbb4d644eb578551b74a50a5236b82ebddc6f8633264cde261e3639e5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_alertariesgo_mdef_18022019_60402ff9/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_alertariesgo_mdef_18022019_60402ff9/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_alertariesgo_mdef_18022019_60402ff9/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.574748, -22.25236, -62.260665, -10.313477]
---

# Municipios alertariesgo MDEF 18/02/2019

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:municipios_alertariesgo_mdef_18022019_60402ff9`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_municipios_alertariesgo_mdef_18022019_60402ff9`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_alertariesgo_mdef_18022019_60402ff9)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 96
- **Extensión WGS84:** `[-69.574748, -22.25236, -62.260665, -10.313477]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_alertariesgo_mdef_18022019_60402ff9/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_municipios_alertariesgo_mdef_18022019_60402ff9) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_alertariesgo_mdef_18022019_60402ff9`).
[^metadata]: Metadatos de geonode:municipios_alertariesgo_mdef_18022019_60402ff9 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_alertariesgo_mdef_18022019_60402ff9/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_alertariesgo_mdef_18022019_60402ff9/datapackage.json`).
