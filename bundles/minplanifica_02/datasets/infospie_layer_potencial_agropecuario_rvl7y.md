---
type: "Dataset"
title: "layer_potencial_agropecuario_rvl7y"
description: "Capa vectorial infospie:layer_potencial_agropecuario_rvl7y de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_potencial_agropecuario_rvl7y"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infospie_layer_potencial_agropecuario_rvl7y)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_potencial_agropecuario_rvl7y/metadata.json"
    title: "Metadatos de infospie:layer_potencial_agropecuario_rvl7y en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_potencial_agropecuario_rvl7y/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_potencial_agropecuario_rvl7y"
    alt_label:
      - "infospie:layer_potencial_agropecuario_rvl7y"
      - "geodatosbolivia_minplanifica_infospie_layer_potencial_agropecuario_rvl7y"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_potencial_agropecuario_rvl7y/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 48424763
      sha256: "3ab966f0db8d6d195322dc5ce2e0aef94b536bb9a44ed0bf2ae992908f4781f2"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_potencial_agropecuario_rvl7y/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 240743311
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_potencial_agropecuario_rvl7y/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 48265867
      sha256: "88e880f2eb96d61b26540e4a8bbb722505260826145b47b9e7938b8362413275"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_potencial_agropecuario_rvl7y/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_potencial_agropecuario_rvl7y/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_potencial_agropecuario_rvl7y/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454722, -9.670194]
---

# layer_potencial_agropecuario_rvl7y

Capa vectorial infospie:layer_potencial_agropecuario_rvl7y de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infospie:layer_potencial_agropecuario_rvl7y`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infospie_layer_potencial_agropecuario_rvl7y`](https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_potencial_agropecuario_rvl7y)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 305223
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454722, -9.670194]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_potencial_agropecuario_rvl7y/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infospie_layer_potencial_agropecuario_rvl7y) (`https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_potencial_agropecuario_rvl7y`).
[^metadata]: Metadatos de infospie:layer_potencial_agropecuario_rvl7y en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_potencial_agropecuario_rvl7y/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_potencial_agropecuario_rvl7y/datapackage.json`).
