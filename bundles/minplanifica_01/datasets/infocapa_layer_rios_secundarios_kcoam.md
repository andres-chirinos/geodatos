---
type: "Dataset"
title: "layer_rios_secundarios_kcoam"
description: "Capa vectorial infocapa:layer_rios_secundarios_kcoam de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_rios_secundarios_kcoam"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_rios_secundarios_kcoam)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_rios_secundarios_kcoam/metadata.json"
    title: "Metadatos de infocapa:layer_rios_secundarios_kcoam en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_rios_secundarios_kcoam/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_rios_secundarios_kcoam"
    alt_label:
      - "infocapa:layer_rios_secundarios_kcoam"
      - "geodatosbolivia_minplanifica_infocapa_layer_rios_secundarios_kcoam"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_rios_secundarios_kcoam/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5635814
      sha256: "de35959848b77acae278db75f80505eceb78cf50122411de07912c04607705f8"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_rios_secundarios_kcoam/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 20396894
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_rios_secundarios_kcoam/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1842127
      sha256: "b409d95feac5cbb5795f33fb2501681bc4fb24a788e52653f5675c09ea23bcd1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_rios_secundarios_kcoam/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_rios_secundarios_kcoam/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_rios_secundarios_kcoam/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.639169, -22.893175, -57.570952, -10.655635]
---

# layer_rios_secundarios_kcoam

Capa vectorial infocapa:layer_rios_secundarios_kcoam de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_rios_secundarios_kcoam`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_rios_secundarios_kcoam`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_rios_secundarios_kcoam)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 32455
- **Extensión WGS84:** `[-69.639169, -22.893175, -57.570952, -10.655635]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_rios_secundarios_kcoam/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_rios_secundarios_kcoam) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_rios_secundarios_kcoam`).
[^metadata]: Metadatos de infocapa:layer_rios_secundarios_kcoam en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_rios_secundarios_kcoam/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_rios_secundarios_kcoam/datapackage.json`).
