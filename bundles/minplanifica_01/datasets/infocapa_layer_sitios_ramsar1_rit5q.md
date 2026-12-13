---
type: "Dataset"
title: "layer_sitios_ramsar1_rit5q"
description: "Capa vectorial infocapa:layer_sitios_ramsar1_rit5q de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_sitios_ramsar1_rit5q"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_sitios_ramsar1_rit5q)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_sitios_ramsar1_rit5q/metadata.json"
    title: "Metadatos de infocapa:layer_sitios_ramsar1_rit5q en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_sitios_ramsar1_rit5q/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_sitios_ramsar1_rit5q"
    alt_label:
      - "infocapa:layer_sitios_ramsar1_rit5q"
      - "geodatosbolivia_minplanifica_infocapa_layer_sitios_ramsar1_rit5q"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_sitios_ramsar1_rit5q/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1217179
      sha256: "d979644422d9c0abadb36bef247392e1673a936810601664190cbe7a993bdb40"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_sitios_ramsar1_rit5q/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3697469
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_sitios_ramsar1_rit5q/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 164797
      sha256: "4cb7e816a1fcb6896917553ade83958598ceead9442976e8b4de79ac503dcf38"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_sitios_ramsar1_rit5q/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_sitios_ramsar1_rit5q/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_sitios_ramsar1_rit5q/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.413406, -22.897144, -57.454434, -10.466793]
---

# layer_sitios_ramsar1_rit5q

Capa vectorial infocapa:layer_sitios_ramsar1_rit5q de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_sitios_ramsar1_rit5q`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_sitios_ramsar1_rit5q`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_sitios_ramsar1_rit5q)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 155
- **Extensión WGS84:** `[-69.413406, -22.897144, -57.454434, -10.466793]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_sitios_ramsar1_rit5q/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_sitios_ramsar1_rit5q) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_sitios_ramsar1_rit5q`).
[^metadata]: Metadatos de infocapa:layer_sitios_ramsar1_rit5q en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_sitios_ramsar1_rit5q/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_sitios_ramsar1_rit5q/datapackage.json`).
