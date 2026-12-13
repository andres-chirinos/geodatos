---
type: "Dataset"
title: "layer_quemas_e_incendios_2016_zwaju"
description: "Capa vectorial infocapa:layer_quemas_e_incendios_2016_zwaju de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_quemas_e_incendios_2016_zwaju"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_quemas_e_incendios_2016_zwaju)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_quemas_e_incendios_2016_zwaju/metadata.json"
    title: "Metadatos de infocapa:layer_quemas_e_incendios_2016_zwaju en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_quemas_e_incendios_2016_zwaju/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_quemas_e_incendios_2016_zwaju"
    alt_label:
      - "infocapa:layer_quemas_e_incendios_2016_zwaju"
      - "geodatosbolivia_minplanifica_infocapa_layer_quemas_e_incendios_2016_zwaju"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_quemas_e_incendios_2016_zwaju/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 84059257
      sha256: "7e28124b312329ed412e51660501aefefb4b4ab0d77f17528df201b119f62e37"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_quemas_e_incendios_2016_zwaju/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 824945220
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_quemas_e_incendios_2016_zwaju/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 42787257
      sha256: "abad9f61699f2b55184e757b459ee21c840a42a6e647fc3ae7db7289c03c5ecf"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_quemas_e_incendios_2016_zwaju/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_quemas_e_incendios_2016_zwaju/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_quemas_e_incendios_2016_zwaju/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.565707, -22.874232, -57.549241, -9.716501]
---

# layer_quemas_e_incendios_2016_zwaju

Capa vectorial infocapa:layer_quemas_e_incendios_2016_zwaju de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_quemas_e_incendios_2016_zwaju`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_quemas_e_incendios_2016_zwaju`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_quemas_e_incendios_2016_zwaju)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 408154
- **Extensión WGS84:** `[-69.565707, -22.874232, -57.549241, -9.716501]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_quemas_e_incendios_2016_zwaju/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_quemas_e_incendios_2016_zwaju) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_quemas_e_incendios_2016_zwaju`).
[^metadata]: Metadatos de infocapa:layer_quemas_e_incendios_2016_zwaju en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_quemas_e_incendios_2016_zwaju/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_quemas_e_incendios_2016_zwaju/datapackage.json`).
