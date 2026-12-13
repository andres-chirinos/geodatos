---
type: "Dataset"
title: "layer_unidades_hidrograficas_de_gestion_rlnco"
description: "Capa vectorial infocapa:layer_unidades_hidrograficas_de_gestion_rlnco de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_unidades_hidrograficas_de_gestion_rlnco"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_unidades_hidrograficas_de_gestion_rlnco)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_unidades_hidrograficas_de_gestion_rlnco/metadata.json"
    title: "Metadatos de infocapa:layer_unidades_hidrograficas_de_gestion_rlnco en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_unidades_hidrograficas_de_gestion_rlnco/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_unidades_hidrograficas_de_gestion_rlnco"
    alt_label:
      - "infocapa:layer_unidades_hidrograficas_de_gestion_rlnco"
      - "geodatosbolivia_minplanifica_infocapa_layer_unidades_hidrograficas_de_gestion_rlnco"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_unidades_hidrograficas_de_gestion_rlnco/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 29779879
      sha256: "5342c6c272a37dbc88ccb178460285774ec3874378835950eee06c05233ebb69"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_unidades_hidrograficas_de_gestion_rlnco/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 97056227
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_unidades_hidrograficas_de_gestion_rlnco/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 5471944
      sha256: "46292b4861528a6f38a18eb214864f7a2ebb0aea64f8de140355ee620f3e6a23"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_unidades_hidrograficas_de_gestion_rlnco/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_unidades_hidrograficas_de_gestion_rlnco/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_unidades_hidrograficas_de_gestion_rlnco/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644412, -22.906219, -57.454433, -9.669631]
---

# layer_unidades_hidrograficas_de_gestion_rlnco

Capa vectorial infocapa:layer_unidades_hidrograficas_de_gestion_rlnco de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_unidades_hidrograficas_de_gestion_rlnco`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_unidades_hidrograficas_de_gestion_rlnco`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_unidades_hidrograficas_de_gestion_rlnco)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 170
- **Extensión WGS84:** `[-69.644412, -22.906219, -57.454433, -9.669631]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_unidades_hidrograficas_de_gestion_rlnco/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_unidades_hidrograficas_de_gestion_rlnco) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_unidades_hidrograficas_de_gestion_rlnco`).
[^metadata]: Metadatos de infocapa:layer_unidades_hidrograficas_de_gestion_rlnco en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_unidades_hidrograficas_de_gestion_rlnco/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_unidades_hidrograficas_de_gestion_rlnco/datapackage.json`).
