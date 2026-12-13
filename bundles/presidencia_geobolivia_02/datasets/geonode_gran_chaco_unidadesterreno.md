---
type: "Dataset"
title: "Mapa de unidades de terreno de la macroregión del Chaco Boliviano_ 2006"
description: "El mapa muestra el conjunto de unidades de terreno identificadas en la macroregión del chaco boliviano, unidades homogéneas en cuanto a forma de la tierra, descritas por provincia fisiográfica y a nivel de gran paisaje. Base sobre la cual se realizan los análisis de suelo y finalmente el Plan de us…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_unidadesterreno"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_unidadesterreno)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_unidadesterreno/metadata.json"
    title: "Metadatos de geonode:gran_chaco_unidadesterreno en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_unidadesterreno/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de unidades de terreno de la macroregión del Chaco Boliviano_ 2006"
    alt_label:
      - "geonode:gran_chaco_unidadesterreno"
      - "geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_unidadesterreno"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_unidadesterreno/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1157868
      sha256: "44dc51158f9e7d5aed8e696fb3790930a6eeda9d717cdbd6b63006f336586c72"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_unidadesterreno/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3758699
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_unidadesterreno/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 464660
      sha256: "1a51214a33b7c74bdb7bb8f40e9a96bb3205259c1fb06e47e8ea58436a3b1ea6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_unidadesterreno/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_unidadesterreno/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_unidadesterreno/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.441418, -22.338207, -58.773683, -18.00804]
---

# Mapa de unidades de terreno de la macroregión del Chaco Boliviano_ 2006

El mapa muestra el conjunto de unidades de terreno identificadas en la macroregión del chaco boliviano, unidades homogéneas en cuanto a forma de la tierra, descritas por provincia fisiográfica y a nivel de gran paisaje. Base sobre la cual se realizan los análisis de suelo y finalmente el Plan de uso del Suelo.\\nElaborado por el proyecto "Plan de ordenamiento territorial del chaco boliviano" (PLANCHACO) en el año 2006, producto del esfuerzo del Estado Boliviano, a través del Ministerio de Planificación del Desarrollo, mediante el Viceministerio de Planificación Territorial y Medio Ambiente en coordinación con la Mancomunidad de Municipios del Chaco Boliviano (MANCHABOL) con el apoyo financiero del PNUD.

## Ficha técnica

- **Capa original:** `geonode:gran_chaco_unidadesterreno`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_unidadesterreno`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_unidadesterreno)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 680
- **Extensión WGS84:** `[-64.441418, -22.338207, -58.773683, -18.00804]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_unidadesterreno/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_unidadesterreno) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_unidadesterreno`).
[^metadata]: Metadatos de geonode:gran_chaco_unidadesterreno en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_unidadesterreno/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_unidadesterreno/datapackage.json`).
