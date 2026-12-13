---
type: "Dataset"
title: "Pozos MDRyT 2016 al 2019 Plan Sequias"
description: "La presente cobertura contiene los pozos de agua establecidos por el Ministerio de Desarrollo Rural y Tierras (MDRyT) entre las gestiones 2016 al 2019, para el Plan de Sequías, en el territorio nacional, información obtenida del Viceministerio de Defensa social a septiembre del 2020."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pozos_mdryt_16_19"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_pozos_mdryt_16_19)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pozos_mdryt_16_19/metadata.json"
    title: "Metadatos de geonode:pozos_mdryt_16_19 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pozos_mdryt_16_19/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Pozos MDRyT 2016 al 2019 Plan Sequias"
    alt_label:
      - "geonode:pozos_mdryt_16_19"
      - "geodatosbolivia_presidencia_geobolivia_geonode_pozos_mdryt_16_19"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pozos_mdryt_16_19/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 34290
      sha256: "a74d8370a139e199ad9883601d908aeb093e99a20b7b13e204c13df5f0c33778"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pozos_mdryt_16_19/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 267593
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pozos_mdryt_16_19/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 30057
      sha256: "ba0d00f2371f77bc64d90c8cdc8799d7868894c04c500648d8d888ae29eb6566"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pozos_mdryt_16_19/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pozos_mdryt_16_19/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pozos_mdryt_16_19/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-121.82, -42.44, -60.0, -13.18]
---

# Pozos MDRyT 2016 al 2019 Plan Sequias

La presente cobertura contiene los pozos de agua establecidos por el Ministerio de Desarrollo Rural y Tierras (MDRyT) entre las gestiones 2016 al 2019, para el Plan de Sequías, en el territorio nacional, información obtenida del Viceministerio de Defensa social a septiembre del 2020.

## Ficha técnica

- **Capa original:** `geonode:pozos_mdryt_16_19`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_pozos_mdryt_16_19`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pozos_mdryt_16_19)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 793
- **Extensión WGS84:** `[-121.82, -42.44, -60.0, -13.18]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pozos_mdryt_16_19/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_pozos_mdryt_16_19) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pozos_mdryt_16_19`).
[^metadata]: Metadatos de geonode:pozos_mdryt_16_19 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pozos_mdryt_16_19/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pozos_mdryt_16_19/datapackage.json`).
