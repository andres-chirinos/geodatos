---
type: "Dataset"
title: "Mapa de Vegetación de Bolivia"
description: "Mapa compilado en base a trabajos ecológicos de vegetación, informes inéditos integrado por interpretación sobre imágenes satelitarias Lansat y Spot, además de fotografías aéreas y trabajos de campo, parte del proyecto \"Mapa de Biodiversidad y Territorios Indígenas\". Compilación realizada por Riber…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_vegetacion_segun_clasificacion_de_liberman_oclqc"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_vegetacion_segun_clasificacion_de_liberman_oclqc)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vegetacion_segun_clasificacion_de_liberman_oclqc/metadata.json"
    title: "Metadatos de infospie:layer_vegetacion_segun_clasificacion_de_liberman_oclqc en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vegetacion_segun_clasificacion_de_liberman_oclqc/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Vegetación de Bolivia"
    alt_label:
      - "infospie:layer_vegetacion_segun_clasificacion_de_liberman_oclqc"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_vegetacion_segun_clasificacion_de_liberman_oclqc"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_vegetacion_segun_clasificacion_de_liberman_oclqc/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 15654207
      sha256: "1e47b60caf693310cbb180663394ad5c331c58d0775d9ffbee4abfc4a4f98d35"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_vegetacion_segun_clasificacion_de_liberman_oclqc/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 54774734
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_vegetacion_segun_clasificacion_de_liberman_oclqc/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 5332994
      sha256: "cbacb2f46b74cfeea78ada23f61e14f87e68962813ddad47992cf0820dac4cbf"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vegetacion_segun_clasificacion_de_liberman_oclqc/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vegetacion_segun_clasificacion_de_liberman_oclqc/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vegetacion_segun_clasificacion_de_liberman_oclqc/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.638341, -22.897886, -57.462038, -9.671079]
---

# Mapa de Vegetación de Bolivia

Mapa compilado en base a trabajos ecológicos de vegetación, informes inéditos integrado por interpretación sobre imágenes satelitarias Lansat y Spot, además de fotografías aéreas y trabajos de campo, parte del proyecto "Mapa de Biodiversidad y Territorios Indígenas". Compilación realizada por Ribera, Liberman, Beck y Moraes.

## Ficha técnica

- **Capa original:** `infospie:layer_vegetacion_segun_clasificacion_de_liberman_oclqc`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_vegetacion_segun_clasificacion_de_liberman_oclqc`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_vegetacion_segun_clasificacion_de_liberman_oclqc)[^archive]
- **Fecha de archivado:** `2026-05-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1931
- **Extensión WGS84:** `[-69.638341, -22.897886, -57.462038, -9.671079]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vegetacion_segun_clasificacion_de_liberman_oclqc/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_vegetacion_segun_clasificacion_de_liberman_oclqc) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_vegetacion_segun_clasificacion_de_liberman_oclqc`).
[^metadata]: Metadatos de infospie:layer_vegetacion_segun_clasificacion_de_liberman_oclqc en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vegetacion_segun_clasificacion_de_liberman_oclqc/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vegetacion_segun_clasificacion_de_liberman_oclqc/datapackage.json`).
