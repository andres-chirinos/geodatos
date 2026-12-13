---
type: "Dataset"
title: "layer_quemas_e_incendios_2016_islwy"
description: "Capa vectorial infocapa:layer_quemas_e_incendios_2016_islwy de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_quemas_e_incendios_2016_islwy"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_quemas_e_incendios_2016_islwy)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_quemas_e_incendios_2016_islwy/metadata.json"
    title: "Metadatos de infocapa:layer_quemas_e_incendios_2016_islwy en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_quemas_e_incendios_2016_islwy/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_quemas_e_incendios_2016_islwy"
    alt_label:
      - "infocapa:layer_quemas_e_incendios_2016_islwy"
      - "geodatosbolivia_minplanifica_infocapa_layer_quemas_e_incendios_2016_islwy"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_quemas_e_incendios_2016_islwy/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 83446521
      sha256: "c3ea7389302c2b029da9598b5b66e4e341cc97b501350e6ebdc813543999bcff"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_quemas_e_incendios_2016_islwy/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 854786847
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_quemas_e_incendios_2016_islwy/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 58018365
      sha256: "d9b900af8be970c4b62754a05d4099eca6916b38e6c4c18fc794c370b94236a9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_quemas_e_incendios_2016_islwy/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_quemas_e_incendios_2016_islwy/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_quemas_e_incendios_2016_islwy/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.565707, -22.874232, -57.549241, -9.716501]
---

# layer_quemas_e_incendios_2016_islwy

Capa vectorial infocapa:layer_quemas_e_incendios_2016_islwy de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_quemas_e_incendios_2016_islwy`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_quemas_e_incendios_2016_islwy`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_quemas_e_incendios_2016_islwy)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 408154
- **Extensión WGS84:** `[-69.565707, -22.874232, -57.549241, -9.716501]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_quemas_e_incendios_2016_islwy/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_quemas_e_incendios_2016_islwy) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_quemas_e_incendios_2016_islwy`).
[^metadata]: Metadatos de infocapa:layer_quemas_e_incendios_2016_islwy en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_quemas_e_incendios_2016_islwy/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_quemas_e_incendios_2016_islwy/datapackage.json`).
