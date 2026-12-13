---
type: "Dataset"
title: "layer_salares_y_lagunas_a_nivel_nacional_4x443"
description: "Capa vectorial infocapa:layer_salares_y_lagunas_a_nivel_nacional_4x443 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_salares_y_lagunas_a_nivel_nacional_4x443"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_salares_y_lagunas_a_nivel_nacional_4x443)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_salares_y_lagunas_a_nivel_nacional_4x443/metadata.json"
    title: "Metadatos de infocapa:layer_salares_y_lagunas_a_nivel_nacional_4x443 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_salares_y_lagunas_a_nivel_nacional_4x443/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_salares_y_lagunas_a_nivel_nacional_4x443"
    alt_label:
      - "infocapa:layer_salares_y_lagunas_a_nivel_nacional_4x443"
      - "geodatosbolivia_minplanifica_infocapa_layer_salares_y_lagunas_a_nivel_nacional_4x443"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_salares_y_lagunas_a_nivel_nacional_4x443/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 14090
      sha256: "4ccd878187e62c1f65bc830ea11985b77bf09961a6cedd1136adb8166144bd05"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_salares_y_lagunas_a_nivel_nacional_4x443/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 27952
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_salares_y_lagunas_a_nivel_nacional_4x443/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 28670
      sha256: "8cfe249b947c48c56eab09787d0dbb202ef464310124f484af551be3966c0564"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_salares_y_lagunas_a_nivel_nacional_4x443/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_salares_y_lagunas_a_nivel_nacional_4x443/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_salares_y_lagunas_a_nivel_nacional_4x443/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.009451, -22.650836, -66.770712, -17.989192]
---

# layer_salares_y_lagunas_a_nivel_nacional_4x443

Capa vectorial infocapa:layer_salares_y_lagunas_a_nivel_nacional_4x443 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_salares_y_lagunas_a_nivel_nacional_4x443`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_salares_y_lagunas_a_nivel_nacional_4x443`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_salares_y_lagunas_a_nivel_nacional_4x443)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 24
- **Extensión WGS84:** `[-69.009451, -22.650836, -66.770712, -17.989192]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_salares_y_lagunas_a_nivel_nacional_4x443/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_salares_y_lagunas_a_nivel_nacional_4x443) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_salares_y_lagunas_a_nivel_nacional_4x443`).
[^metadata]: Metadatos de infocapa:layer_salares_y_lagunas_a_nivel_nacional_4x443 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_salares_y_lagunas_a_nivel_nacional_4x443/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_salares_y_lagunas_a_nivel_nacional_4x443/datapackage.json`).
