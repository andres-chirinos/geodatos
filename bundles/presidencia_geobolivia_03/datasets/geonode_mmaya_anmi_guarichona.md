---
type: "Dataset"
title: "Área Natural de Manejo Integrado Municipal \"Arroyo Guarichona\" - GAM San Ramón"
description: "Información geográfica del Área Natural de Manejo Integrado Municipal \"Arroyo Guarichona\", creada mediante la Ley Municipal Nº 27/2024 de fecha 04 de julio de 2024, bajo la categoría de Área Natural de Manejo Integrado (ANMI). Tiene el objetivo de promover el manejo integral y sustentable del área…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_anmi_guarichona"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_anmi_guarichona)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_anmi_guarichona/metadata.json"
    title: "Metadatos de geonode:mmaya_anmi_guarichona en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_anmi_guarichona/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área Natural de Manejo Integrado Municipal \"Arroyo Guarichona\" - GAM San Ramón"
    alt_label:
      - "geonode:mmaya_anmi_guarichona"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_anmi_guarichona"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_anmi_guarichona/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 114499
      sha256: "e5023985889dea98286a5977a64854492ecb008d4688edc6eaf6ee524f9cd190"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_anmi_guarichona/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 246874
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_anmi_guarichona/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 35737
      sha256: "4ebe0735ab6fe3aa95a7ed1848e1c7e872e759ee8b1919309be43bbc6acdeb98"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_anmi_guarichona/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_anmi_guarichona/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_anmi_guarichona/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.665301, -13.448172, -64.243547, -12.539689]
---

# Área Natural de Manejo Integrado Municipal "Arroyo Guarichona" - GAM San Ramón

Información geográfica del Área Natural de Manejo Integrado Municipal "Arroyo Guarichona", creada mediante la Ley Municipal Nº 27/2024 de fecha 04 de julio de 2024, bajo la categoría de Área Natural de Manejo Integrado (ANMI). Tiene el objetivo de promover el manejo integral y sustentable del área protegida municipal para prevenir la degradación de los recursos hidrobiológicos, sábanas, bosques y suelos. Se encuentra en el municipio de San Ramón del departamento de Beni.

## Ficha técnica

- **Capa original:** `geonode:mmaya_anmi_guarichona`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_anmi_guarichona`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_anmi_guarichona)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-64.665301, -13.448172, -64.243547, -12.539689]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_anmi_guarichona/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_anmi_guarichona) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_anmi_guarichona`).
[^metadata]: Metadatos de geonode:mmaya_anmi_guarichona en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_anmi_guarichona/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_anmi_guarichona/datapackage.json`).
