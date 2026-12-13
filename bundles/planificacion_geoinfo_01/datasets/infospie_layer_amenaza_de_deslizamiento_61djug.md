---
type: "Dataset"
title: "Amenaza de Deslizamiento"
description: "El mapa presenta el nivel de amenaza por deslizamientos clasificadas en el grado de amenaza en el territorio nacional."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geoinfo"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_deslizamiento_61djug"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_deslizamiento_61djug)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_deslizamiento_61djug/metadata.json"
    title: "Metadatos de infospie:layer_amenaza_de_deslizamiento_61djug en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_deslizamiento_61djug/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Amenaza de Deslizamiento"
    alt_label:
      - "infospie:layer_amenaza_de_deslizamiento_61djug"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_deslizamiento_61djug"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_deslizamiento_61djug/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8690543
      sha256: "ae99138e80b0f7ffe029a6ba5b8c10363c85caeaa7096b4c3fe2fc7e77aa2872"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_deslizamiento_61djug/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 47708651
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_deslizamiento_61djug/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 5461485
      sha256: "aaa3f99e8f2905c3e3c55f7691fcc911e2c8d4ee32cef79394e7b15d2d24b0ca"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geoinfo.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_deslizamiento_61djug/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_deslizamiento_61djug/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_deslizamiento_61djug/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.632502, -22.902961, -57.458202, -9.697261]
---

# Amenaza de Deslizamiento

El mapa presenta el nivel de amenaza por deslizamientos clasificadas en el grado de amenaza en el territorio nacional.

## Ficha técnica

- **Capa original:** `infospie:layer_amenaza_de_deslizamiento_61djug`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_deslizamiento_61djug`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_deslizamiento_61djug)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 23422
- **Extensión WGS84:** `[-69.632502, -22.902961, -57.458202, -9.697261]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_deslizamiento_61djug/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_deslizamiento_61djug) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_deslizamiento_61djug`).
[^metadata]: Metadatos de infospie:layer_amenaza_de_deslizamiento_61djug en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_deslizamiento_61djug/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_deslizamiento_61djug/datapackage.json`).
