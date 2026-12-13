---
type: "Dataset"
title: "layer_amenaza_de_incendios_oexlsh"
description: "Capa vectorial infocapa:layer_amenaza_de_incendios_oexlsh de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_amenaza_de_incendios_oexlsh"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_amenaza_de_incendios_oexlsh)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_amenaza_de_incendios_oexlsh/metadata.json"
    title: "Metadatos de infocapa:layer_amenaza_de_incendios_oexlsh en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_amenaza_de_incendios_oexlsh/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_amenaza_de_incendios_oexlsh"
    alt_label:
      - "infocapa:layer_amenaza_de_incendios_oexlsh"
      - "geodatosbolivia_minplanifica_infocapa_layer_amenaza_de_incendios_oexlsh"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_amenaza_de_incendios_oexlsh/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 23475722
      sha256: "9f9b1c604f05c7dc9000a90b4a51ff2b41e3f036c7cdcec95a5388ae94346b65"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_amenaza_de_incendios_oexlsh/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 253037303
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_amenaza_de_incendios_oexlsh/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 35153967
      sha256: "ff990deee071b0633b7bab5e6e68ebb90b9fb471233c56e5eadc6127e383e42f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_amenaza_de_incendios_oexlsh/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_amenaza_de_incendios_oexlsh/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_amenaza_de_incendios_oexlsh/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.882827, -57.45735, -9.669633]
---

# layer_amenaza_de_incendios_oexlsh

Capa vectorial infocapa:layer_amenaza_de_incendios_oexlsh de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_amenaza_de_incendios_oexlsh`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_amenaza_de_incendios_oexlsh`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_amenaza_de_incendios_oexlsh)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 341596
- **Extensión WGS84:** `[-69.644931, -22.882827, -57.45735, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_amenaza_de_incendios_oexlsh/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_amenaza_de_incendios_oexlsh) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_amenaza_de_incendios_oexlsh`).
[^metadata]: Metadatos de infocapa:layer_amenaza_de_incendios_oexlsh en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_amenaza_de_incendios_oexlsh/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_amenaza_de_incendios_oexlsh/datapackage.json`).
