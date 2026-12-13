---
type: "Dataset"
title: "Mapa de rios Principales de Bolivia"
description: "Este mapa nos muestra información sobre los principales afluentes de agua superficial en el territorio Boliviano, nos muestra los principales cursos de agua que se encuentran en cada región y algunos de ellos llegan a servir como divisoria de limites internacionales, esto nos ayuda a conocer la may…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_rios_poligono"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_rios_poligono)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rios_poligono/metadata.json"
    title: "Metadatos de geonode:rios_poligono en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rios_poligono/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de rios Principales de Bolivia"
    alt_label:
      - "geonode:rios_poligono"
      - "geodatosbolivia_presidencia_geobolivia_geonode_rios_poligono"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_rios_poligono/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 931631
      sha256: "b5b552a23f815aec4fee429718d8e95e0a991b8a440b0356f533f3d9d6da2c3a"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_rios_poligono/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2002701
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_rios_poligono/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 198684
      sha256: "59066bb1f6b4bfae220305d5168cecb83cbe837e6587b9ae68b459fb81e4f8de"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rios_poligono/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rios_poligono/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rios_poligono/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.631143, -22.935994, -57.674864, -9.664261]
---

# Mapa de rios Principales de Bolivia

Este mapa nos muestra información sobre los principales afluentes de agua superficial en el territorio Boliviano, nos muestra los principales cursos de agua que se encuentran en cada región y algunos de ellos llegan a servir como divisoria de limites internacionales, esto nos ayuda a conocer la mayor donde se encuentra la mayor cantidad de recursos hídricos en Bolivia, dicha información fue elaborada por el Sistema Único Nacional de Información de la Tierra (SUNIT)

## Ficha técnica

- **Capa original:** `geonode:rios_poligono`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_rios_poligono`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_rios_poligono)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 179
- **Extensión WGS84:** `[-69.631143, -22.935994, -57.674864, -9.664261]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rios_poligono/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_rios_poligono) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_rios_poligono`).
[^metadata]: Metadatos de geonode:rios_poligono en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rios_poligono/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rios_poligono/datapackage.json`).
