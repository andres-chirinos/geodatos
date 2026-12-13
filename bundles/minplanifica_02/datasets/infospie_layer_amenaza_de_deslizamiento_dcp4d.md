---
type: "Dataset"
title: "layer_amenaza_de_deslizamiento_dcp4d"
description: "Capa vectorial infospie:layer_amenaza_de_deslizamiento_dcp4d de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_amenaza_de_deslizamiento_dcp4d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infospie_layer_amenaza_de_deslizamiento_dcp4d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_amenaza_de_deslizamiento_dcp4d/metadata.json"
    title: "Metadatos de infospie:layer_amenaza_de_deslizamiento_dcp4d en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_amenaza_de_deslizamiento_dcp4d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_amenaza_de_deslizamiento_dcp4d"
    alt_label:
      - "infospie:layer_amenaza_de_deslizamiento_dcp4d"
      - "geodatosbolivia_minplanifica_infospie_layer_amenaza_de_deslizamiento_dcp4d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_amenaza_de_deslizamiento_dcp4d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8417918
      sha256: "605e3055efd3b93dff8bfffd45d5937cc6514a15d1b7eec4c5308f247fa1d8da"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_amenaza_de_deslizamiento_dcp4d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 47633744
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_amenaza_de_deslizamiento_dcp4d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 5130289
      sha256: "a165072ea288b421f8ec4c5fe19d1fd5f983db9da56eb6a8b1f34bc9d020ea5b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_amenaza_de_deslizamiento_dcp4d/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_amenaza_de_deslizamiento_dcp4d/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_amenaza_de_deslizamiento_dcp4d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.632502, -22.902961, -57.458202, -9.697261]
---

# layer_amenaza_de_deslizamiento_dcp4d

Capa vectorial infospie:layer_amenaza_de_deslizamiento_dcp4d de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infospie:layer_amenaza_de_deslizamiento_dcp4d`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infospie_layer_amenaza_de_deslizamiento_dcp4d`](https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_amenaza_de_deslizamiento_dcp4d)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 23422
- **Extensión WGS84:** `[-69.632502, -22.902961, -57.458202, -9.697261]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_amenaza_de_deslizamiento_dcp4d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infospie_layer_amenaza_de_deslizamiento_dcp4d) (`https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_amenaza_de_deslizamiento_dcp4d`).
[^metadata]: Metadatos de infospie:layer_amenaza_de_deslizamiento_dcp4d en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_amenaza_de_deslizamiento_dcp4d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_amenaza_de_deslizamiento_dcp4d/datapackage.json`).
