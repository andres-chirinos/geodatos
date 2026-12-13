---
type: "Dataset"
title: "layer_pozos_mi_riego_z5gkn"
description: "Capa vectorial infocapa:layer_pozos_mi_riego_z5gkn de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_pozos_mi_riego_z5gkn"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_pozos_mi_riego_z5gkn)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_pozos_mi_riego_z5gkn/metadata.json"
    title: "Metadatos de infocapa:layer_pozos_mi_riego_z5gkn en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_pozos_mi_riego_z5gkn/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_pozos_mi_riego_z5gkn"
    alt_label:
      - "infocapa:layer_pozos_mi_riego_z5gkn"
      - "geodatosbolivia_minplanifica_infocapa_layer_pozos_mi_riego_z5gkn"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_pozos_mi_riego_z5gkn/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 27805
      sha256: "c0259e725b3a2e4a11f684c22b4d53dacdc230abf019dc175439d7105210a500"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_pozos_mi_riego_z5gkn/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 118041
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_pozos_mi_riego_z5gkn/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 31681
      sha256: "0015739e05a51f4f3ddd81e62b110b3faeae1bd78916caeac8f625c519e365ff"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_pozos_mi_riego_z5gkn/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_pozos_mi_riego_z5gkn/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_pozos_mi_riego_z5gkn/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.244338, -22.705939, -62.476136, -15.36833]
---

# layer_pozos_mi_riego_z5gkn

Capa vectorial infocapa:layer_pozos_mi_riego_z5gkn de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_pozos_mi_riego_z5gkn`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_pozos_mi_riego_z5gkn`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_pozos_mi_riego_z5gkn)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 370
- **Extensión WGS84:** `[-69.244338, -22.705939, -62.476136, -15.36833]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_pozos_mi_riego_z5gkn/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_pozos_mi_riego_z5gkn) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_pozos_mi_riego_z5gkn`).
[^metadata]: Metadatos de infocapa:layer_pozos_mi_riego_z5gkn en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_pozos_mi_riego_z5gkn/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_pozos_mi_riego_z5gkn/datapackage.json`).
