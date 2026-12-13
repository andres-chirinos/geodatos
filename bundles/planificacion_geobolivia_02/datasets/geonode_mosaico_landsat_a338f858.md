---
type: "Dataset"
title: "Índice de imágenes Satelitales LANDSAT de Bolivia"
description: "Mosaico de polígonos que hacen referencia a las imágenes satelitales Landsat que cubren el territorio boliviano."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mosaico_landsat_a338f858"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mosaico_landsat_a338f858)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mosaico_landsat_a338f858/metadata.json"
    title: "Metadatos de geonode:mosaico_landsat_a338f858 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mosaico_landsat_a338f858/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Índice de imágenes Satelitales LANDSAT de Bolivia"
    alt_label:
      - "geonode:mosaico_landsat_a338f858"
      - "geodatosbolivia_planificacion_geobolivia_geonode_mosaico_landsat_a338f858"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mosaico_landsat_a338f858/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7707
      sha256: "070b61e68e4f434d63ae7b67b3947e254d6f6c6c9f13bc08e43ace9f086cdea3"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mosaico_landsat_a338f858/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 29698
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mosaico_landsat_a338f858/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 50520
      sha256: "b899607c4102fde4ff97f6e1417b60d25de4f4caa96a3ca4491ca58a790adfa2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mosaico_landsat_a338f858/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mosaico_landsat_a338f858/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mosaico_landsat_a338f858/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-71.173492, -24.000073, -56.51416, -9.241224]
---

# Índice de imágenes Satelitales LANDSAT de Bolivia

Mosaico de polígonos que hacen referencia a las imágenes satelitales Landsat que cubren el territorio boliviano.

## Ficha técnica

- **Capa original:** `geonode:mosaico_landsat_a338f858`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_mosaico_landsat_a338f858`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mosaico_landsat_a338f858)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 75
- **Extensión WGS84:** `[-71.173492, -24.000073, -56.51416, -9.241224]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mosaico_landsat_a338f858/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mosaico_landsat_a338f858) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mosaico_landsat_a338f858`).
[^metadata]: Metadatos de geonode:mosaico_landsat_a338f858 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mosaico_landsat_a338f858/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mosaico_landsat_a338f858/datapackage.json`).
