---
type: "Dataset"
title: "Estanques Piscícolas PAPS II - Trópico de Cochabamba FONADIN 2017_ Bolivia"
description: "Esta cobertura geográfica muestra la localización de 662 estanques piscícolas en el trópico de Cochabamba, es parte del Apoyo Presupuestario Sectorial del Programa de Apoyo a la Política Sectorial para implementar la Estrategia Nacional de Desarrollo Integral con Coca (PAPS II), información obtenid…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_estanque_piscicolas_paps_ii"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_estanque_piscicolas_paps_ii)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estanque_piscicolas_paps_ii/metadata.json"
    title: "Metadatos de geonode:estanque_piscicolas_paps_ii en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estanque_piscicolas_paps_ii/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Estanques Piscícolas PAPS II - Trópico de Cochabamba FONADIN 2017_ Bolivia"
    alt_label:
      - "geonode:estanque_piscicolas_paps_ii"
      - "geodatosbolivia_presidencia_geobolivia_geonode_estanque_piscicolas_paps_ii"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_estanque_piscicolas_paps_ii/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 46964
      sha256: "dde5070b51506dd0fd201836abfb0a56d5caefe4a19b75149adf59afe050eb6b"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_estanque_piscicolas_paps_ii/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 273785
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_estanque_piscicolas_paps_ii/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 32878
      sha256: "515678ed1402831ed8d9aa26fb726edfa46303205e2e239dc681d66307aa107f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estanque_piscicolas_paps_ii/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estanque_piscicolas_paps_ii/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estanque_piscicolas_paps_ii/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.895323, -17.217368, -64.535149, -16.492556]
---

# Estanques Piscícolas PAPS II - Trópico de Cochabamba FONADIN 2017_ Bolivia

Esta cobertura geográfica muestra la localización de 662 estanques piscícolas en el trópico de Cochabamba, es parte del Apoyo Presupuestario Sectorial del Programa de Apoyo a la Política Sectorial para implementar la Estrategia Nacional de Desarrollo Integral con Coca (PAPS II), información obtenida del Fondo Nacional de Desarrollo Integral - FONADIN.

## Ficha técnica

- **Capa original:** `geonode:estanque_piscicolas_paps_ii`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_estanque_piscicolas_paps_ii`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_estanque_piscicolas_paps_ii)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 662
- **Extensión WGS84:** `[-65.895323, -17.217368, -64.535149, -16.492556]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estanque_piscicolas_paps_ii/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_estanque_piscicolas_paps_ii) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_estanque_piscicolas_paps_ii`).
[^metadata]: Metadatos de geonode:estanque_piscicolas_paps_ii en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estanque_piscicolas_paps_ii/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estanque_piscicolas_paps_ii/datapackage.json`).
