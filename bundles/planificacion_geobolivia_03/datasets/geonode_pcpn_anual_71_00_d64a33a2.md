---
type: "Dataset"
title: "Distribución de precipitaciones medias anuales de Bolivia (2014)"
description: "Esta información presenta la distribución de precipitaciones medias anuales em milímetros por año, elaborada en base al empleo de isoyetas (lineas que unen puntos de similar precipitación), brindando un panorama del comportamiento de precipitación en nuestro país. Elaborado por el Servicio Nacional…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_pcpn_anual_71_00_d64a33a2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_pcpn_anual_71_00_d64a33a2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pcpn_anual_71_00_d64a33a2/metadata.json"
    title: "Metadatos de geonode:pcpn_anual_71_00_d64a33a2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pcpn_anual_71_00_d64a33a2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Distribución de precipitaciones medias anuales de Bolivia (2014)"
    alt_label:
      - "geonode:pcpn_anual_71_00_d64a33a2"
      - "geodatosbolivia_planificacion_geobolivia_geonode_pcpn_anual_71_00_d64a33a2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_pcpn_anual_71_00_d64a33a2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 418308
      sha256: "5a560ddd716b0363cf7992dd5e7c97024d7c0929acb0805b7a048c92ebe95f5c"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_pcpn_anual_71_00_d64a33a2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 803308
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_pcpn_anual_71_00_d64a33a2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 131297
      sha256: "a852f19d61b3f81bc67195b10a9ab5d571581a4b3163899c414c1c03ecea179b"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pcpn_anual_71_00_d64a33a2/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pcpn_anual_71_00_d64a33a2/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pcpn_anual_71_00_d64a33a2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.895281, -22.92977, -57.409121, -9.642298]
---

# Distribución de precipitaciones medias anuales de Bolivia (2014)

Esta información presenta la distribución de precipitaciones medias anuales em milímetros por año, elaborada en base al empleo de isoyetas (lineas que unen puntos de similar precipitación), brindando un panorama del comportamiento de precipitación en nuestro país. Elaborado por el Servicio Nacional de Meteorologia e Hidrología (SENAMHI) con datos actualizados a mayo de 2014.

## Ficha técnica

- **Capa original:** `geonode:pcpn_anual_71_00_d64a33a2`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_pcpn_anual_71_00_d64a33a2`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_pcpn_anual_71_00_d64a33a2)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 83
- **Extensión WGS84:** `[-69.895281, -22.92977, -57.409121, -9.642298]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pcpn_anual_71_00_d64a33a2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_pcpn_anual_71_00_d64a33a2) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_pcpn_anual_71_00_d64a33a2`).
[^metadata]: Metadatos de geonode:pcpn_anual_71_00_d64a33a2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pcpn_anual_71_00_d64a33a2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pcpn_anual_71_00_d64a33a2/datapackage.json`).
