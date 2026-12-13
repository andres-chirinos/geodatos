---
type: "Dataset"
title: "Zonas y Área de Operación de Energía Eléctrica_ Bolivia 2021"
description: "El mapa muestra información gráfica de las zonas de concesión y zonas para el ejercicio de la actividad de distribución de energía eléctrica otorgada a empresas y cooperativas cuya demanda de energía es mayor a 2000 kV y Áreas de operación otorgada a empresas y cooperativas con demanda menor a 2000…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areas_operacion_2021"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_areas_operacion_2021)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_operacion_2021/metadata.json"
    title: "Metadatos de geonode:areas_operacion_2021 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_operacion_2021/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Zonas y Área de Operación de Energía Eléctrica_ Bolivia 2021"
    alt_label:
      - "geonode:areas_operacion_2021"
      - "geodatosbolivia_presidencia_geobolivia_geonode_areas_operacion_2021"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areas_operacion_2021/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3884651
      sha256: "fe6b17727c22fd4fb38cd4df4774eea03304aef6b93a22264c9fbf38c23601ed"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areas_operacion_2021/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7539324
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areas_operacion_2021/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1050338
      sha256: "966cfc9216e23e6595d3b59d8bb7ad080c1848653089cd6c18e2641c7df3e7ee"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_operacion_2021/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_operacion_2021/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_operacion_2021/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.604529, -22.870306, -57.703628, -10.501822]
---

# Zonas y Área de Operación de Energía Eléctrica_ Bolivia 2021

El mapa muestra información gráfica de las zonas de concesión y zonas para el ejercicio de la actividad de distribución de energía eléctrica otorgada a empresas y cooperativas cuya demanda de energía es mayor a 2000 kV y Áreas de operación otorgada a empresas y cooperativas con demanda menor a 2000 kV, proyección geográfica. Información obtenida del Viceministerio de Electricidad y Energías Alternativas.

## Ficha técnica

- **Capa original:** `geonode:areas_operacion_2021`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_areas_operacion_2021`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areas_operacion_2021)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 213
- **Extensión WGS84:** `[-69.604529, -22.870306, -57.703628, -10.501822]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_operacion_2021/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_areas_operacion_2021) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areas_operacion_2021`).
[^metadata]: Metadatos de geonode:areas_operacion_2021 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_operacion_2021/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_operacion_2021/datapackage.json`).
