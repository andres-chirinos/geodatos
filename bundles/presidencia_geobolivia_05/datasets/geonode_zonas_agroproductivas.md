---
type: "Dataset"
title: "Grandes Zonas Productivas de Bolivia"
description: "Para la descripción individual de las mismas, se consideró características técnicas, sociales, económicas, clima, fisiografía,geología, altitud entre otros, por diferentes autores especializados en el tema.Así mismo se consideró sus características fisiográficas para determinar previa identificació…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_zonas_agroproductivas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_zonas_agroproductivas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zonas_agroproductivas/metadata.json"
    title: "Metadatos de geonode:zonas_agroproductivas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zonas_agroproductivas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Grandes Zonas Productivas de Bolivia"
    alt_label:
      - "geonode:zonas_agroproductivas"
      - "geodatosbolivia_presidencia_geobolivia_geonode_zonas_agroproductivas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_zonas_agroproductivas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 624441
      sha256: "ac2708e12fa4649641a81c55dc8f85c13ab601b689104576d61100fdf74f738f"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_zonas_agroproductivas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1234499
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_zonas_agroproductivas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 144603
      sha256: "adcec326f03a26e74b7232593c3bea81ad93bf3850982ec78eeb435784f8f664"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zonas_agroproductivas/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zonas_agroproductivas/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zonas_agroproductivas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644495, -22.905969, -57.454167, -9.669053]
---

# Grandes Zonas Productivas de Bolivia

Para la descripción individual de las mismas, se consideró características técnicas, sociales, económicas, clima, fisiografía,geología, altitud entre otros, por diferentes autores especializados en el tema.Así mismo se consideró sus características fisiográficas para determinar previa identificación de capacidades y potencialidades agropecuarias, para coadyuvar en el proceso de gestión de riesgo agropecuario y principalmente en la planificación del desarrollo, dado los cambios climáticos en los sistemas de producción comprendidos en cada gran región.

## Ficha técnica

- **Capa original:** `geonode:zonas_agroproductivas`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_zonas_agroproductivas`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_zonas_agroproductivas)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 19
- **Extensión WGS84:** `[-69.644495, -22.905969, -57.454167, -9.669053]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zonas_agroproductivas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_zonas_agroproductivas) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_zonas_agroproductivas`).
[^metadata]: Metadatos de geonode:zonas_agroproductivas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zonas_agroproductivas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zonas_agroproductivas/datapackage.json`).
