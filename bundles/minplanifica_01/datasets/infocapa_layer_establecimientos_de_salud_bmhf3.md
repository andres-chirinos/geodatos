---
type: "Dataset"
title: "layer_establecimientos_de_salud_bmhf3"
description: "Capa vectorial infocapa:layer_establecimientos_de_salud_bmhf3 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_establecimientos_de_salud_bmhf3"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_establecimientos_de_salud_bmhf3)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_establecimientos_de_salud_bmhf3/metadata.json"
    title: "Metadatos de infocapa:layer_establecimientos_de_salud_bmhf3 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_establecimientos_de_salud_bmhf3/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_establecimientos_de_salud_bmhf3"
    alt_label:
      - "infocapa:layer_establecimientos_de_salud_bmhf3"
      - "geodatosbolivia_minplanifica_infocapa_layer_establecimientos_de_salud_bmhf3"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_establecimientos_de_salud_bmhf3/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 111456
      sha256: "48d9ac0c6bf0383ddf92441d91da0323a3159d7a69215623cb43da4d1f5f3c1f"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_establecimientos_de_salud_bmhf3/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 820159
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_establecimientos_de_salud_bmhf3/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 83072
      sha256: "8d7d9bc56f1405cefcb0a187117b3a06eeeb994b31818ca4013292abb86f3b08"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_establecimientos_de_salud_bmhf3/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_establecimientos_de_salud_bmhf3/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_establecimientos_de_salud_bmhf3/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.567, -22.845, -57.710361, -10.014602]
---

# layer_establecimientos_de_salud_bmhf3

Capa vectorial infocapa:layer_establecimientos_de_salud_bmhf3 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_establecimientos_de_salud_bmhf3`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_establecimientos_de_salud_bmhf3`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_establecimientos_de_salud_bmhf3)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2810
- **Extensión WGS84:** `[-69.567, -22.845, -57.710361, -10.014602]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_establecimientos_de_salud_bmhf3/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_establecimientos_de_salud_bmhf3) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_establecimientos_de_salud_bmhf3`).
[^metadata]: Metadatos de infocapa:layer_establecimientos_de_salud_bmhf3 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_establecimientos_de_salud_bmhf3/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_establecimientos_de_salud_bmhf3/datapackage.json`).
