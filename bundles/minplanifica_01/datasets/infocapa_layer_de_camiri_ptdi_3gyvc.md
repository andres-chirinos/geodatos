---
type: "Dataset"
title: "layer_de_camiri__ptdi_3gyvc"
description: "Capa vectorial infocapa:layer_de_camiri__ptdi_3gyvc de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_de_camiri_ptdi_3gyvc"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_de_camiri_ptdi_3gyvc)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_de_camiri_ptdi_3gyvc/metadata.json"
    title: "Metadatos de infocapa:layer_de_camiri__ptdi_3gyvc en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_de_camiri_ptdi_3gyvc/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_de_camiri__ptdi_3gyvc"
    alt_label:
      - "infocapa:layer_de_camiri__ptdi_3gyvc"
      - "geodatosbolivia_minplanifica_infocapa_layer_de_camiri_ptdi_3gyvc"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_de_camiri_ptdi_3gyvc/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 18708
      sha256: "13f8931d53b1bc7a89a70904581f01566d346aa540b23bf31761f30b1b99361a"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_de_camiri_ptdi_3gyvc/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 57299
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_de_camiri_ptdi_3gyvc/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24706
      sha256: "8953228def562e060c2a776987e134a18fc3c8e2323719c1c604c76c5b00a58b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_de_camiri_ptdi_3gyvc/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_de_camiri_ptdi_3gyvc/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_de_camiri_ptdi_3gyvc/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.546058, -20.052433, -63.509905, -20.008114]
---

# layer_de_camiri__ptdi_3gyvc

Capa vectorial infocapa:layer_de_camiri__ptdi_3gyvc de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_de_camiri__ptdi_3gyvc`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_de_camiri_ptdi_3gyvc`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_de_camiri_ptdi_3gyvc)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 10
- **Extensión WGS84:** `[-63.546058, -20.052433, -63.509905, -20.008114]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_de_camiri_ptdi_3gyvc/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_de_camiri_ptdi_3gyvc) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_de_camiri_ptdi_3gyvc`).
[^metadata]: Metadatos de infocapa:layer_de_camiri__ptdi_3gyvc en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_de_camiri_ptdi_3gyvc/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_de_camiri_ptdi_3gyvc/datapackage.json`).
