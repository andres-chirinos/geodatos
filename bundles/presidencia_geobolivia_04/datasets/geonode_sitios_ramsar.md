---
type: "Dataset"
title: "Localización Sitios Ramsar en Bolivia_ 2020"
description: "La información muestra la localización de los sitios Ramsar que se hallan en el territorio nacional, un sitio Ramsar es un humedal, los humedales son vitales para la supervivencia humana, son uno de los entornos más productivos del mundo, y son cunas de diversidad biológica y fuentes de agua y prod…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_sitios_ramsar"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_sitios_ramsar)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sitios_ramsar/metadata.json"
    title: "Metadatos de geonode:sitios_ramsar en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sitios_ramsar/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización Sitios Ramsar en Bolivia_ 2020"
    alt_label:
      - "geonode:sitios_ramsar"
      - "geodatosbolivia_presidencia_geobolivia_geonode_sitios_ramsar"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_sitios_ramsar/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 281779
      sha256: "30fec3c66d7bb01579d5efc811545a86699afc3f606375b8789c5ab7ed387db0"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_sitios_ramsar/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 535402
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_sitios_ramsar/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 70415
      sha256: "22f201499b88150fc6ba498e90195ae34e98402e5501078a3b028cf95d8f0381"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sitios_ramsar/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sitios_ramsar/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sitios_ramsar/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.419866, -22.906568, -57.454433, -10.466793]
---

# Localización Sitios Ramsar en Bolivia_ 2020

La información muestra la localización de los sitios Ramsar que se hallan en el territorio nacional, un sitio Ramsar es un humedal, los humedales son vitales para la supervivencia humana, son uno de los entornos más productivos del mundo, y son cunas de diversidad biológica y fuentes de agua y productividad primaria de las que innumerables especies vegetales y animales dependen para subsistir. Designado como de importancia internacional bajo la Convención de Ramsar, identifica humedales de importancia internacional, especialmente aquellos que proporcionan hábitat para aves acuáticas. Información obtenida del Viceministerio de Medio Ambiente, Biodiversidad, Cambios Climáticos y Gestión y Desarrollo Forestal a fecha septiembre del 2020.

## Ficha técnica

- **Capa original:** `geonode:sitios_ramsar`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_sitios_ramsar`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_sitios_ramsar)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 13
- **Extensión WGS84:** `[-69.419866, -22.906568, -57.454433, -10.466793]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sitios_ramsar/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_sitios_ramsar) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_sitios_ramsar`).
[^metadata]: Metadatos de geonode:sitios_ramsar en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sitios_ramsar/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sitios_ramsar/datapackage.json`).
