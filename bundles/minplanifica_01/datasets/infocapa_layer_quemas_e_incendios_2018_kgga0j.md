---
type: "Dataset"
title: "layer_quemas_e_incendios_2018_kgga0j"
description: "Capa vectorial infocapa:layer_quemas_e_incendios_2018_kgga0j de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_quemas_e_incendios_2018_kgga0j"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_quemas_e_incendios_2018_kgga0j)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_quemas_e_incendios_2018_kgga0j/metadata.json"
    title: "Metadatos de infocapa:layer_quemas_e_incendios_2018_kgga0j en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_quemas_e_incendios_2018_kgga0j/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_quemas_e_incendios_2018_kgga0j"
    alt_label:
      - "infocapa:layer_quemas_e_incendios_2018_kgga0j"
      - "geodatosbolivia_minplanifica_infocapa_layer_quemas_e_incendios_2018_kgga0j"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_quemas_e_incendios_2018_kgga0j/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11765351
      sha256: "ea1aa305c5b0ca492b8e55bd85858550f03674c06e6794a91b7d8aa20323f548"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_quemas_e_incendios_2018_kgga0j/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 118508879
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_quemas_e_incendios_2018_kgga0j/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 9835708
      sha256: "1a0c3fa5c31b2d3a5a5a8ad3c959ee16639496af799fd3196b67658e6678826b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_quemas_e_incendios_2018_kgga0j/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_quemas_e_incendios_2018_kgga0j/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_quemas_e_incendios_2018_kgga0j/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.524668, -22.793465, -57.716563, -9.687139]
---

# layer_quemas_e_incendios_2018_kgga0j

Capa vectorial infocapa:layer_quemas_e_incendios_2018_kgga0j de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_quemas_e_incendios_2018_kgga0j`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_quemas_e_incendios_2018_kgga0j`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_quemas_e_incendios_2018_kgga0j)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 52857
- **Extensión WGS84:** `[-69.524668, -22.793465, -57.716563, -9.687139]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_quemas_e_incendios_2018_kgga0j/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_quemas_e_incendios_2018_kgga0j) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_quemas_e_incendios_2018_kgga0j`).
[^metadata]: Metadatos de infocapa:layer_quemas_e_incendios_2018_kgga0j en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_quemas_e_incendios_2018_kgga0j/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_quemas_e_incendios_2018_kgga0j/datapackage.json`).
