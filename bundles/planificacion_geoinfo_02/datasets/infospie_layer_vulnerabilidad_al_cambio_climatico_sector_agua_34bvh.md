---
type: "Dataset"
title: "Vulnerabilidad al Cambio Climático - Sector Agua"
description: "El mapa muestra la cobertura de vulnerabilidad al cambio climático del sector agua a nivel municipal en Bolivia, elaborada por la APMT, identificando municipios clasificados en niveles de vulnerabilidad de muy alta a baja según su dependencia y sensibilidad de las fuentes de agua superficiales y su…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_al_cambio_climatico_c471089f99ed"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_al_cambio_climatico_c471089f99ed)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_al_cambio_climatico_sector_agua_34bvh/metadata.json"
    title: "Metadatos de infospie:layer_vulnerabilidad_al_cambio_climatico__sector_agua_34bvh en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_al_cambio_climatico_sector_agua_34bvh/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Vulnerabilidad al Cambio Climático - Sector Agua"
    alt_label:
      - "infospie:layer_vulnerabilidad_al_cambio_climatico__sector_agua_34bvh"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_al_cambio_climatico_c471089f99ed"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_al_cambio_climatico_c471089f99ed/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6805363
      sha256: "f104432d84f440955d9bd2b56e2550b9b1e2936a59e63402e5cd197f914ff401"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_al_cambio_climatico_c471089f99ed/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 22017076
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_al_cambio_climatico_c471089f99ed/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1329466
      sha256: "298a658c0e74631b26290d98c1eddf7ccf7547c9c0444589a88154b03636dd17"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_al_cambio_climatico_sector_agua_34bvh/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_al_cambio_climatico_sector_agua_34bvh/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_al_cambio_climatico_sector_agua_34bvh/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Vulnerabilidad al Cambio Climático - Sector Agua

El mapa muestra la cobertura de vulnerabilidad al cambio climático del sector agua a nivel municipal en Bolivia, elaborada por la APMT, identificando municipios clasificados en niveles de vulnerabilidad de muy alta a baja según su dependencia y sensibilidad de las fuentes de agua superficiales y subterráneas frente a los efectos del cambio climático, principalmente sequías.

## Ficha técnica

- **Capa original:** `infospie:layer_vulnerabilidad_al_cambio_climatico__sector_agua_34bvh`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_al_cambio_climatico_c471089f99ed`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_al_cambio_climatico_c471089f99ed)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 341
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_al_cambio_climatico_sector_agua_34bvh/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_al_cambio_climatico_c471089f99ed) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_al_cambio_climatico_c471089f99ed`).
[^metadata]: Metadatos de infospie:layer_vulnerabilidad_al_cambio_climatico__sector_agua_34bvh en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_al_cambio_climatico_sector_agua_34bvh/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_al_cambio_climatico_sector_agua_34bvh/datapackage.json`).
