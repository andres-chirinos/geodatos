---
type: "Dataset"
title: "Plantas de generación eléctrica (2018)"
description: "Distribución y localización espacial de la generación de energía eléctrica en Bolivia mostrando centrales hidroeléctricas que aprovechan la fuerza del agua de los ríos para producir electricidad y termoeléctricas que producen electricidad utilizando energía del petróleo, a escala 1:4.500.000. Elabo…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_planta_generacion_2018_23ed1abe"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_planta_generacion_2018_23ed1abe)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_planta_generacion_2018_23ed1abe/metadata.json"
    title: "Metadatos de geonode:planta_generacion_2018_23ed1abe en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_planta_generacion_2018_23ed1abe/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plantas de generación eléctrica (2018)"
    alt_label:
      - "geonode:planta_generacion_2018_23ed1abe"
      - "geodatosbolivia_planificacion_geobolivia_geonode_planta_generacion_2018_23ed1abe"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_planta_generacion_2018_23ed1abe/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9546
      sha256: "d6c3968102f3c6e3fde41c4fa6fec9819822cdc74dc29b04ae1e28d2c8313f4b"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_planta_generacion_2018_23ed1abe/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 33666
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_planta_generacion_2018_23ed1abe/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22403
      sha256: "8b39246d3ea51dee586dd4d2b7ff011c8c9ae0ecd8cd526c57b5d89c29272ebc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_planta_generacion_2018_23ed1abe/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_planta_generacion_2018_23ed1abe/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_planta_generacion_2018_23ed1abe/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.815806, -22.726243, -58.043194, -10.536779]
---

# Plantas de generación eléctrica (2018)

Distribución y localización espacial de la generación de energía eléctrica en Bolivia mostrando centrales hidroeléctricas que aprovechan la fuerza del agua de los ríos para producir electricidad y termoeléctricas que producen electricidad utilizando energía del petróleo, a escala 1:4.500.000. Elaborado por la Autoridad de Fiscalización y Control Social de electricidad (AE) con datos actualizados a marzo de 2018.

## Ficha técnica

- **Capa original:** `geonode:planta_generacion_2018_23ed1abe`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_planta_generacion_2018_23ed1abe`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_planta_generacion_2018_23ed1abe)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 106
- **Extensión WGS84:** `[-68.815806, -22.726243, -58.043194, -10.536779]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_planta_generacion_2018_23ed1abe/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_planta_generacion_2018_23ed1abe) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_planta_generacion_2018_23ed1abe`).
[^metadata]: Metadatos de geonode:planta_generacion_2018_23ed1abe en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_planta_generacion_2018_23ed1abe/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_planta_generacion_2018_23ed1abe/datapackage.json`).
