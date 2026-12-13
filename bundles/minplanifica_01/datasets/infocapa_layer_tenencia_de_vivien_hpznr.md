---
type: "Dataset"
title: "layer_tenencia_de_vivien_hpznr"
description: "Capa vectorial infocapa:layer_tenencia_de_vivien_hpznr de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_tenencia_de_vivien_hpznr"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_tenencia_de_vivien_hpznr)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_tenencia_de_vivien_hpznr/metadata.json"
    title: "Metadatos de infocapa:layer_tenencia_de_vivien_hpznr en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_tenencia_de_vivien_hpznr/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_tenencia_de_vivien_hpznr"
    alt_label:
      - "infocapa:layer_tenencia_de_vivien_hpznr"
      - "geodatosbolivia_minplanifica_infocapa_layer_tenencia_de_vivien_hpznr"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_tenencia_de_vivien_hpznr/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 873618
      sha256: "86bc309fe6abfa841a7835b273f357a57d0c5d463fe58298cef33912f580fe38"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_tenencia_de_vivien_hpznr/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2791840
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_tenencia_de_vivien_hpznr/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 221491
      sha256: "c6a1ff6eff6759d5f954f3126917d107551c3ab4ac81784fc081ce1d66121de7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_tenencia_de_vivien_hpznr/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_tenencia_de_vivien_hpznr/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_tenencia_de_vivien_hpznr/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.291933, -17.391312, -63.214621, -17.29115]
---

# layer_tenencia_de_vivien_hpznr

Capa vectorial infocapa:layer_tenencia_de_vivien_hpznr de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_tenencia_de_vivien_hpznr`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_tenencia_de_vivien_hpznr`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_tenencia_de_vivien_hpznr)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1940
- **Extensión WGS84:** `[-63.291933, -17.391312, -63.214621, -17.29115]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_tenencia_de_vivien_hpznr/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_tenencia_de_vivien_hpznr) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_tenencia_de_vivien_hpznr`).
[^metadata]: Metadatos de infocapa:layer_tenencia_de_vivien_hpznr en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_tenencia_de_vivien_hpznr/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_tenencia_de_vivien_hpznr/datapackage.json`).
