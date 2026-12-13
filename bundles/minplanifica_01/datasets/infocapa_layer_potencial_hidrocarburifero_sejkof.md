---
type: "Dataset"
title: "layer_potencial_hidrocarburifero_sejkof"
description: "Capa vectorial infocapa:layer_potencial_hidrocarburifero_sejkof de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_potencial_hidrocarburifero_sejkof"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_potencial_hidrocarburifero_sejkof)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_potencial_hidrocarburifero_sejkof/metadata.json"
    title: "Metadatos de infocapa:layer_potencial_hidrocarburifero_sejkof en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_potencial_hidrocarburifero_sejkof/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_potencial_hidrocarburifero_sejkof"
    alt_label:
      - "infocapa:layer_potencial_hidrocarburifero_sejkof"
      - "geodatosbolivia_minplanifica_infocapa_layer_potencial_hidrocarburifero_sejkof"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_potencial_hidrocarburifero_sejkof/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7202298
      sha256: "fc0bc57b751c2c07d63cd33f8e59c3dfa0fda323e754830205e58b499db6def2"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_potencial_hidrocarburifero_sejkof/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 24558774
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_potencial_hidrocarburifero_sejkof/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1840303
      sha256: "74250bd46755f8b0dcb3efad0ac66bdfc906dfe80e5fcb639415158a894203ea"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_potencial_hidrocarburifero_sejkof/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_potencial_hidrocarburifero_sejkof/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_potencial_hidrocarburifero_sejkof/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454702, -9.669735]
---

# layer_potencial_hidrocarburifero_sejkof

Capa vectorial infocapa:layer_potencial_hidrocarburifero_sejkof de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_potencial_hidrocarburifero_sejkof`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_potencial_hidrocarburifero_sejkof`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_potencial_hidrocarburifero_sejkof)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 537
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454702, -9.669735]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_potencial_hidrocarburifero_sejkof/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_potencial_hidrocarburifero_sejkof) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_potencial_hidrocarburifero_sejkof`).
[^metadata]: Metadatos de infocapa:layer_potencial_hidrocarburifero_sejkof en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_potencial_hidrocarburifero_sejkof/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_potencial_hidrocarburifero_sejkof/datapackage.json`).
