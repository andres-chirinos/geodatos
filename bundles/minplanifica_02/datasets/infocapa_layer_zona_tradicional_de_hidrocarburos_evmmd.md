---
type: "Dataset"
title: "layer_zona_tradicional_de_hidrocarburos_evmmd"
description: "Capa vectorial infocapa:layer_zona_tradicional_de_hidrocarburos_evmmd de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_zona_tradicional_de_hidrocarburos_evmmd"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_zona_tradicional_de_hidrocarburos_evmmd)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_zona_tradicional_de_hidrocarburos_evmmd/metadata.json"
    title: "Metadatos de infocapa:layer_zona_tradicional_de_hidrocarburos_evmmd en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_zona_tradicional_de_hidrocarburos_evmmd/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_zona_tradicional_de_hidrocarburos_evmmd"
    alt_label:
      - "infocapa:layer_zona_tradicional_de_hidrocarburos_evmmd"
      - "geodatosbolivia_minplanifica_infocapa_layer_zona_tradicional_de_hidrocarburos_evmmd"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_zona_tradicional_de_hidrocarburos_evmmd/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6318
      sha256: "5b687847c3ca7fa4200bf1ecbb4400d0a7653b26fae9c0af8ac4d0915191823f"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_zona_tradicional_de_hidrocarburos_evmmd/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7190
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_zona_tradicional_de_hidrocarburos_evmmd/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20905
      sha256: "396e411fa2f3d72b2b1a259b34676bc500349291d0907569bd7159d22a442264"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_zona_tradicional_de_hidrocarburos_evmmd/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_zona_tradicional_de_hidrocarburos_evmmd/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_zona_tradicional_de_hidrocarburos_evmmd/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.998882, -22.740503, -62.006592, -16.824085]
---

# layer_zona_tradicional_de_hidrocarburos_evmmd

Capa vectorial infocapa:layer_zona_tradicional_de_hidrocarburos_evmmd de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_zona_tradicional_de_hidrocarburos_evmmd`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_zona_tradicional_de_hidrocarburos_evmmd`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_zona_tradicional_de_hidrocarburos_evmmd)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-64.998882, -22.740503, -62.006592, -16.824085]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_zona_tradicional_de_hidrocarburos_evmmd/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_zona_tradicional_de_hidrocarburos_evmmd) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_zona_tradicional_de_hidrocarburos_evmmd`).
[^metadata]: Metadatos de infocapa:layer_zona_tradicional_de_hidrocarburos_evmmd en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_zona_tradicional_de_hidrocarburos_evmmd/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_zona_tradicional_de_hidrocarburos_evmmd/datapackage.json`).
