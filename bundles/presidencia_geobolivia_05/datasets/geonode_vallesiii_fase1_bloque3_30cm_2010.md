---
type: "Dataset"
title: "Mosaico de fotografias aereas Region Valles III Fase 1 - Bloque 3, 2010"
description: "Cobertura de fotografías aéreas de la región de los valles del Departamento de La Paz, correspondiente a los Municipios de San Andrés de Machaca, Santiago de Machaca, Caquiaviri, Calacoto, Coro Coro, Santiago de Callapa, Chacarilla, San Pedro de Curahuara y San Pedro de Totora. Capturadas en el año…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_vallesiii_fase1_bloque3_30cm_2010"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_vallesiii_fase1_bloque3_30cm_2010)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vallesiii_fase1_bloque3_30cm_2010/metadata.json"
    title: "Metadatos de geonode:vallesiii_fase1__bloque3_30cm_2010 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vallesiii_fase1_bloque3_30cm_2010/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mosaico de fotografias aereas Region Valles III Fase 1 - Bloque 3, 2010"
    alt_label:
      - "geonode:vallesiii_fase1__bloque3_30cm_2010"
      - "geodatosbolivia_presidencia_geobolivia_geonode_vallesiii_fase1_bloque3_30cm_2010"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_vallesiii_fase1_bloque3_30cm_2010/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 29696
      sha256: "f2401a0eaefa306f4f2c4bcf5c5bd507b133eb982adfde2b34b2ea4d5a11c150"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_vallesiii_fase1_bloque3_30cm_2010/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 176346
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_vallesiii_fase1_bloque3_30cm_2010/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 38958
      sha256: "483cef7273a691a74bb701e4d2b6365765a82ad6e37ce338d51160770644b6e3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vallesiii_fase1_bloque3_30cm_2010/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vallesiii_fase1_bloque3_30cm_2010/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vallesiii_fase1_bloque3_30cm_2010/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.272228, -17.787023, -67.920886, -16.772694]
---

# Mosaico de fotografias aereas Region Valles III Fase 1 - Bloque 3, 2010

Cobertura de fotografías aéreas de la región de los valles del Departamento de La Paz, correspondiente a los Municipios de San Andrés de Machaca, Santiago de Machaca, Caquiaviri, Calacoto, Coro Coro, Santiago de Callapa, Chacarilla, San Pedro de Curahuara y San Pedro de Totora. Capturadas en el año 2010 por la Fase 1 - Bloque 3 del vuelo aerofotogramétrico (Region Valles III) con una resolución espacial de 30 centímetros.  Elaborado por el Servicio Nacional de Aerofotogrametría (SNA), única entidad autorizada para realizar este tipo de trabajo aéreo.

## Ficha técnica

- **Capa original:** `geonode:vallesiii_fase1__bloque3_30cm_2010`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_vallesiii_fase1_bloque3_30cm_2010`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_vallesiii_fase1_bloque3_30cm_2010)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 456
- **Extensión WGS84:** `[-69.272228, -17.787023, -67.920886, -16.772694]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vallesiii_fase1_bloque3_30cm_2010/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_vallesiii_fase1_bloque3_30cm_2010) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_vallesiii_fase1_bloque3_30cm_2010`).
[^metadata]: Metadatos de geonode:vallesiii_fase1__bloque3_30cm_2010 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vallesiii_fase1_bloque3_30cm_2010/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vallesiii_fase1_bloque3_30cm_2010/datapackage.json`).
