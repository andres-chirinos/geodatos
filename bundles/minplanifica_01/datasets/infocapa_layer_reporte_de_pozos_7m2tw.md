---
type: "Dataset"
title: "layer_reporte_de_pozos_7m2tw"
description: "Capa vectorial infocapa:layer_reporte_de_pozos_7m2tw de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_reporte_de_pozos_7m2tw"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_reporte_de_pozos_7m2tw)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_reporte_de_pozos_7m2tw/metadata.json"
    title: "Metadatos de infocapa:layer_reporte_de_pozos_7m2tw en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_reporte_de_pozos_7m2tw/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_reporte_de_pozos_7m2tw"
    alt_label:
      - "infocapa:layer_reporte_de_pozos_7m2tw"
      - "geodatosbolivia_minplanifica_infocapa_layer_reporte_de_pozos_7m2tw"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_reporte_de_pozos_7m2tw/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 499977
      sha256: "a7483e54f7aa63d782742931e886523086d8cee8fb92f33af18a3a485f0a6559"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_reporte_de_pozos_7m2tw/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7252560
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_reporte_de_pozos_7m2tw/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 138484
      sha256: "9bc3036c5d66688df34546c8128850ca5e1d132517fbf9f30495c77f86ecbda1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_reporte_de_pozos_7m2tw/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_reporte_de_pozos_7m2tw/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_reporte_de_pozos_7m2tw/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.273526, -22.2262, -57.717222, -10.799864]
---

# layer_reporte_de_pozos_7m2tw

Capa vectorial infocapa:layer_reporte_de_pozos_7m2tw de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_reporte_de_pozos_7m2tw`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_reporte_de_pozos_7m2tw`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_reporte_de_pozos_7m2tw)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6629
- **Extensión WGS84:** `[-69.273526, -22.2262, -57.717222, -10.799864]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_reporte_de_pozos_7m2tw/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_reporte_de_pozos_7m2tw) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_reporte_de_pozos_7m2tw`).
[^metadata]: Metadatos de infocapa:layer_reporte_de_pozos_7m2tw en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_reporte_de_pozos_7m2tw/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_reporte_de_pozos_7m2tw/datapackage.json`).
