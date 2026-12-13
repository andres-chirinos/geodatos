---
type: "Dataset"
title: "layer_distribucion_de_manzanos_en_el_a_rpkbn"
description: "Capa vectorial infocapa:layer_distribucion_de_manzanos_en_el_a_rpkbn de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_distribucion_de_manzanos_en_el_a_rpkbn"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_distribucion_de_manzanos_en_el_a_rpkbn)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_distribucion_de_manzanos_en_el_a_rpkbn/metadata.json"
    title: "Metadatos de infocapa:layer_distribucion_de_manzanos_en_el_a_rpkbn en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_distribucion_de_manzanos_en_el_a_rpkbn/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_distribucion_de_manzanos_en_el_a_rpkbn"
    alt_label:
      - "infocapa:layer_distribucion_de_manzanos_en_el_a_rpkbn"
      - "geodatosbolivia_minplanifica_infocapa_layer_distribucion_de_manzanos_en_el_a_rpkbn"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_distribucion_de_manzanos_en_el_a_rpkbn/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 321975
      sha256: "6c75ec4a97093d7459318ee0bf119a0bd937fdb51017aaa9ba9cb08c36171c3c"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_distribucion_de_manzanos_en_el_a_rpkbn/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 875100
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_distribucion_de_manzanos_en_el_a_rpkbn/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 105608
      sha256: "25906ba208e051e7248ebf38343c41dff71e8cad56a3801ba534154a281255be"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_distribucion_de_manzanos_en_el_a_rpkbn/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_distribucion_de_manzanos_en_el_a_rpkbn/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_distribucion_de_manzanos_en_el_a_rpkbn/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.545393, -20.063186, -63.509796, -19.991725]
---

# layer_distribucion_de_manzanos_en_el_a_rpkbn

Capa vectorial infocapa:layer_distribucion_de_manzanos_en_el_a_rpkbn de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_distribucion_de_manzanos_en_el_a_rpkbn`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_distribucion_de_manzanos_en_el_a_rpkbn`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_distribucion_de_manzanos_en_el_a_rpkbn)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 820
- **Extensión WGS84:** `[-63.545393, -20.063186, -63.509796, -19.991725]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_distribucion_de_manzanos_en_el_a_rpkbn/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_distribucion_de_manzanos_en_el_a_rpkbn) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_distribucion_de_manzanos_en_el_a_rpkbn`).
[^metadata]: Metadatos de infocapa:layer_distribucion_de_manzanos_en_el_a_rpkbn en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_distribucion_de_manzanos_en_el_a_rpkbn/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_distribucion_de_manzanos_en_el_a_rpkbn/datapackage.json`).
