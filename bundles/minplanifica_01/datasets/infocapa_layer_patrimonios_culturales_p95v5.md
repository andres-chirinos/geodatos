---
type: "Dataset"
title: "layer_patrimonios_culturales_p95v5"
description: "Capa vectorial infocapa:layer_patrimonios_culturales_p95v5 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_patrimonios_culturales_p95v5"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_patrimonios_culturales_p95v5)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_patrimonios_culturales_p95v5/metadata.json"
    title: "Metadatos de infocapa:layer_patrimonios_culturales_p95v5 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_patrimonios_culturales_p95v5/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_patrimonios_culturales_p95v5"
    alt_label:
      - "infocapa:layer_patrimonios_culturales_p95v5"
      - "geodatosbolivia_minplanifica_infocapa_layer_patrimonios_culturales_p95v5"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_patrimonios_culturales_p95v5/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10673
      sha256: "094c848be05d371d36734332c6f062db09173a238d583b285f97aeaed8d97e87"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_patrimonios_culturales_p95v5/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 37453
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_patrimonios_culturales_p95v5/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 27998
      sha256: "f72a351e8204217c22c433045cd2f979b453bce6f5f81fe40a9425248004b3b4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_patrimonios_culturales_p95v5/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_patrimonios_culturales_p95v5/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_patrimonios_culturales_p95v5/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.193204, -22.792008, -60.029583, -11.017931]
---

# layer_patrimonios_culturales_p95v5

Capa vectorial infocapa:layer_patrimonios_culturales_p95v5 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_patrimonios_culturales_p95v5`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_patrimonios_culturales_p95v5`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_patrimonios_culturales_p95v5)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 123
- **Extensión WGS84:** `[-69.193204, -22.792008, -60.029583, -11.017931]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_patrimonios_culturales_p95v5/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_patrimonios_culturales_p95v5) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_patrimonios_culturales_p95v5`).
[^metadata]: Metadatos de infocapa:layer_patrimonios_culturales_p95v5 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_patrimonios_culturales_p95v5/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_patrimonios_culturales_p95v5/datapackage.json`).
