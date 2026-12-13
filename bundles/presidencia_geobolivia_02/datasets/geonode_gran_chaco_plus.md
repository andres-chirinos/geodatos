---
type: "Dataset"
title: "Mapa de plan de uso del suelo de la macroregión del Chaco Boliviano_ 2006"
description: "El mapa muestra el Plan de Uso del Suelo (PLUS) como síntesis de las recomendaciones de uso de la tierra en base a multiples factores biofísicos y socioeconómicos de las unidades de terreno de la región chaqueña. Identificando 6 categorias de uso: tierras de uso agropecuario intensivo, tierras de u…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_plus"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_plus)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_plus/metadata.json"
    title: "Metadatos de geonode:gran_chaco_plus en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_plus/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de plan de uso del suelo de la macroregión del Chaco Boliviano_ 2006"
    alt_label:
      - "geonode:gran_chaco_plus"
      - "geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_plus"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_plus/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 666505
      sha256: "7329afa27418959b7e296cc623fd913a4b59a3e6330a974331c3ac8867d7e9c2"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_plus/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2028253
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_plus/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 272028
      sha256: "b799a035de534901c6cd404126e322e242f13273093ba3e128a75bcbf1bd7061"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_plus/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_plus/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_plus/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.441418, -22.338207, -58.773683, -18.00804]
---

# Mapa de plan de uso del suelo de la macroregión del Chaco Boliviano_ 2006

El mapa muestra el Plan de Uso del Suelo (PLUS) como síntesis de las recomendaciones de uso de la tierra en base a multiples factores biofísicos y socioeconómicos de las unidades de terreno de la región chaqueña. Identificando 6 categorias de uso: tierras de uso agropecuario intensivo, tierras de uso agropecuario extensivo, tierras de uso agrosilvopastoril, tierras de uso forestal, tierras de protección con uso restringido y áreas naturales protegidas.\\n\\nElaborado por el proyecto "Plan de ordenamiento territorial del chaco boliviano" (PLANCHACO) en el año 2006, producto del esfuerzo del Estado Boliviano, a través del Ministerio de Planificación del Desarrollo, mediante el Viceministerio de Planificación Territorial y Medio Ambiente en coordinación con la Mancomunidad de Municipios del Chaco Boliviano (MANCHABOL) con el apoyo financiero del PNUD.

## Ficha técnica

- **Capa original:** `geonode:gran_chaco_plus`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_plus`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_plus)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 324
- **Extensión WGS84:** `[-64.441418, -22.338207, -58.773683, -18.00804]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_plus/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_plus) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_plus`).
[^metadata]: Metadatos de geonode:gran_chaco_plus en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_plus/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_plus/datapackage.json`).
