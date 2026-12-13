---
type: "Dataset"
title: "layer_areas_de_equipamiento_urbano_del_u9acr"
description: "Capa vectorial infocapa:layer_areas_de_equipamiento_urbano_del_u9acr de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_areas_de_equipamiento_urbano_del_u9acr"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_areas_de_equipamiento_urbano_del_u9acr)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_areas_de_equipamiento_urbano_del_u9acr/metadata.json"
    title: "Metadatos de infocapa:layer_areas_de_equipamiento_urbano_del_u9acr en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_areas_de_equipamiento_urbano_del_u9acr/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_areas_de_equipamiento_urbano_del_u9acr"
    alt_label:
      - "infocapa:layer_areas_de_equipamiento_urbano_del_u9acr"
      - "geodatosbolivia_minplanifica_infocapa_layer_areas_de_equipamiento_urbano_del_u9acr"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_areas_de_equipamiento_urbano_del_u9acr/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 18702
      sha256: "5ff83af27dc00d23d6d19651ba1024766f142a6b1d5d870fda21e318e5a0e51f"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_areas_de_equipamiento_urbano_del_u9acr/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 112636
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_areas_de_equipamiento_urbano_del_u9acr/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23587
      sha256: "59b94f562e57a4bb3965ebb82e805227e0b27318354b8a43901c8818bf696f6e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_areas_de_equipamiento_urbano_del_u9acr/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_areas_de_equipamiento_urbano_del_u9acr/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_areas_de_equipamiento_urbano_del_u9acr/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.537679, -20.051839, -63.51101, -20.005825]
---

# layer_areas_de_equipamiento_urbano_del_u9acr

Capa vectorial infocapa:layer_areas_de_equipamiento_urbano_del_u9acr de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_areas_de_equipamiento_urbano_del_u9acr`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_areas_de_equipamiento_urbano_del_u9acr`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_areas_de_equipamiento_urbano_del_u9acr)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 232
- **Extensión WGS84:** `[-63.537679, -20.051839, -63.51101, -20.005825]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_areas_de_equipamiento_urbano_del_u9acr/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_areas_de_equipamiento_urbano_del_u9acr) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_areas_de_equipamiento_urbano_del_u9acr`).
[^metadata]: Metadatos de infocapa:layer_areas_de_equipamiento_urbano_del_u9acr en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_areas_de_equipamiento_urbano_del_u9acr/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_areas_de_equipamiento_urbano_del_u9acr/datapackage.json`).
