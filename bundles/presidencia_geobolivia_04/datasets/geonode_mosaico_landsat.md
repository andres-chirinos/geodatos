---
type: "Dataset"
title: "Indice de imágenes Satelitales LANDSAT de Bolivia"
description: "Mosaico de polígonos que hacen referencia a las imágenes satelitales Landsat que cubren el territorio boliviano."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mosaico_landsat"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mosaico_landsat)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mosaico_landsat/metadata.json"
    title: "Metadatos de geonode:mosaico_landsat en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mosaico_landsat/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Indice de imágenes Satelitales LANDSAT de Bolivia"
    alt_label:
      - "geonode:mosaico_landsat"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mosaico_landsat"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mosaico_landsat/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7527
      sha256: "0bafddcb8f2fe93563bce21ab8de5967242d2d2d0531f3f7ace08a719c86a001"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mosaico_landsat/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 28657
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mosaico_landsat/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 50520
      sha256: "b899607c4102fde4ff97f6e1417b60d25de4f4caa96a3ca4491ca58a790adfa2"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mosaico_landsat/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mosaico_landsat/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mosaico_landsat/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-71.173492, -24.000073, -56.51416, -9.241224]
---

# Indice de imágenes Satelitales LANDSAT de Bolivia

Mosaico de polígonos que hacen referencia a las imágenes satelitales Landsat que cubren el territorio boliviano.

## Ficha técnica

- **Capa original:** `geonode:mosaico_landsat`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mosaico_landsat`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mosaico_landsat)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 75
- **Extensión WGS84:** `[-71.173492, -24.000073, -56.51416, -9.241224]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mosaico_landsat/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mosaico_landsat) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mosaico_landsat`).
[^metadata]: Metadatos de geonode:mosaico_landsat en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mosaico_landsat/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mosaico_landsat/datapackage.json`).
