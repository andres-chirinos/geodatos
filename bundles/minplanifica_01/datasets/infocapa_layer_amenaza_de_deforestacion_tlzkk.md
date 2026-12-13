---
type: "Dataset"
title: "layer_amenaza_de_deforestacion_tlzkk"
description: "Capa vectorial infocapa:layer_amenaza_de_deforestacion_tlzkk de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_amenaza_de_deforestacion_tlzkk"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_amenaza_de_deforestacion_tlzkk)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_amenaza_de_deforestacion_tlzkk/metadata.json"
    title: "Metadatos de infocapa:layer_amenaza_de_deforestacion_tlzkk en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_amenaza_de_deforestacion_tlzkk/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-07-16T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_amenaza_de_deforestacion_tlzkk"
    alt_label:
      - "infocapa:layer_amenaza_de_deforestacion_tlzkk"
      - "geodatosbolivia_minplanifica_infocapa_layer_amenaza_de_deforestacion_tlzkk"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_amenaza_de_deforestacion_tlzkk/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11078841
      sha256: "8e25c942de6e2286a269b79155f72f8575b7da38851cd0a23b60f938cbe01c31"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_amenaza_de_deforestacion_tlzkk/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 41553482
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_amenaza_de_deforestacion_tlzkk/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 3692156
      sha256: "8cd51db260f70af04ccb9709077e3ac9dcfbd8b55c0272a90b1bf67b0f8b9faa"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_amenaza_de_deforestacion_tlzkk/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_amenaza_de_deforestacion_tlzkk/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_amenaza_de_deforestacion_tlzkk/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.538205, -16.420693, -67.226895, -15.099528]
---

# layer_amenaza_de_deforestacion_tlzkk

Capa vectorial infocapa:layer_amenaza_de_deforestacion_tlzkk de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_amenaza_de_deforestacion_tlzkk`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_amenaza_de_deforestacion_tlzkk`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_amenaza_de_deforestacion_tlzkk)[^archive]
- **Fecha de archivado:** `2026-07-16`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9251
- **Extensión WGS84:** `[-68.538205, -16.420693, -67.226895, -15.099528]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_amenaza_de_deforestacion_tlzkk/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_amenaza_de_deforestacion_tlzkk) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_amenaza_de_deforestacion_tlzkk`).
[^metadata]: Metadatos de infocapa:layer_amenaza_de_deforestacion_tlzkk en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_amenaza_de_deforestacion_tlzkk/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_amenaza_de_deforestacion_tlzkk/datapackage.json`).
