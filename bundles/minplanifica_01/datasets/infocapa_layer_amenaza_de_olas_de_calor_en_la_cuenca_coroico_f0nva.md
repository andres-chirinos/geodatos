---
type: "Dataset"
title: "layer_amenaza_de_olas_de_calor_en_la_cuenca_coroico_f0nva"
description: "Capa vectorial infocapa:layer_amenaza_de_olas_de_calor_en_la_cuenca_coroico_f0nva de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_amenaza_de_olas_de_calor_en_la_cuenca_coroico_f0nva"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_amenaza_de_olas_de_calor_en_la_cuenca_coroico_f0nva)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_amenaza_de_olas_de_calor_en_la_cuenca_coroico_f0nva/metadata.json"
    title: "Metadatos de infocapa:layer_amenaza_de_olas_de_calor_en_la_cuenca_coroico_f0nva en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_amenaza_de_olas_de_calor_en_la_cuenca_coroico_f0nva/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-07-21T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_amenaza_de_olas_de_calor_en_la_cuenca_coroico_f0nva"
    alt_label:
      - "infocapa:layer_amenaza_de_olas_de_calor_en_la_cuenca_coroico_f0nva"
      - "geodatosbolivia_minplanifica_infocapa_layer_amenaza_de_olas_de_calor_en_la_cuenca_coroico_f0nva"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_amenaza_de_olas_de_calor_en_la_cuenca_coroico_f0nva/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 199755
      sha256: "c2782470a93d219b2a7e218d1ecf8272c16f318e26e8ad2ff9a4903b01673a70"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_amenaza_de_olas_de_calor_en_la_cuenca_coroico_f0nva/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 648645
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_amenaza_de_olas_de_calor_en_la_cuenca_coroico_f0nva/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 108769
      sha256: "5bfa4e931279b9f96218b0df70aad1cc32f490bc5bb69faff1cb433314890b3d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_amenaza_de_olas_de_calor_en_la_cuenca_coroico_f0nva/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_amenaza_de_olas_de_calor_en_la_cuenca_coroico_f0nva/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_amenaza_de_olas_de_calor_en_la_cuenca_coroico_f0nva/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.538687, -16.411893, -67.22697, -15.10087]
---

# layer_amenaza_de_olas_de_calor_en_la_cuenca_coroico_f0nva

Capa vectorial infocapa:layer_amenaza_de_olas_de_calor_en_la_cuenca_coroico_f0nva de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_amenaza_de_olas_de_calor_en_la_cuenca_coroico_f0nva`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_amenaza_de_olas_de_calor_en_la_cuenca_coroico_f0nva`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_amenaza_de_olas_de_calor_en_la_cuenca_coroico_f0nva)[^archive]
- **Fecha de archivado:** `2026-07-21`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 170
- **Extensión WGS84:** `[-68.538687, -16.411893, -67.22697, -15.10087]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_amenaza_de_olas_de_calor_en_la_cuenca_coroico_f0nva/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_amenaza_de_olas_de_calor_en_la_cuenca_coroico_f0nva) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_amenaza_de_olas_de_calor_en_la_cuenca_coroico_f0nva`).
[^metadata]: Metadatos de infocapa:layer_amenaza_de_olas_de_calor_en_la_cuenca_coroico_f0nva en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_amenaza_de_olas_de_calor_en_la_cuenca_coroico_f0nva/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_amenaza_de_olas_de_calor_en_la_cuenca_coroico_f0nva/datapackage.json`).
