---
type: "Dataset"
title: "administracion_aduanera_2018"
description: "Capa vectorial pnot:administracion_aduanera_2018 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "minplanifica"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_pnot_administracion_aduanera_2018"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_pnot_administracion_aduanera_2018)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_administracion_aduanera_2018/metadata.json"
    title: "Metadatos de pnot:administracion_aduanera_2018 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_administracion_aduanera_2018/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "administracion_aduanera_2018"
    alt_label:
      - "pnot:administracion_aduanera_2018"
      - "geodatosbolivia_minplanifica_pnot_administracion_aduanera_2018"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_pnot_administracion_aduanera_2018/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10961
      sha256: "58e60482ca9fe12f1e972b10317c3011e6abffe320b37e43027ba0d2e588a5fb"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_pnot_administracion_aduanera_2018/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26573
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_pnot_administracion_aduanera_2018/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25504
      sha256: "de01611b86ab56813bd72bcf0257100cc0bf28d60e2ed0ccdca269dde302eaf3"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/minplanifica.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_administracion_aduanera_2018/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_administracion_aduanera_2018/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_administracion_aduanera_2018/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-72.09864, -22.73151, -57.68706, -10.80818]
---

# administracion_aduanera_2018

Capa vectorial pnot:administracion_aduanera_2018 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `pnot:administracion_aduanera_2018`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_pnot_administracion_aduanera_2018`](https://archive.org/details/geodatosbolivia_minplanifica_pnot_administracion_aduanera_2018)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 62
- **Extensión WGS84:** `[-72.09864, -22.73151, -57.68706, -10.80818]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_administracion_aduanera_2018/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_pnot_administracion_aduanera_2018) (`https://archive.org/details/geodatosbolivia_minplanifica_pnot_administracion_aduanera_2018`).
[^metadata]: Metadatos de pnot:administracion_aduanera_2018 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_administracion_aduanera_2018/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_administracion_aduanera_2018/datapackage.json`).
