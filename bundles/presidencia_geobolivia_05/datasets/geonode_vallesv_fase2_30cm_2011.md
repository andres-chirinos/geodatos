---
type: "Dataset"
title: "Mosaico de fotografias aereas Region Valles V - Fase 2, 2011"
description: "Cobertura de fotografías aéreas de la región de los valles, correspondiente a a las provincias Oropeza, Yamparaez, Zudañes y Azurduy del Departamento de Chuquisaca y Campero del Departamento de Cochabamba, capturadas en el año 2011 por la fase 2 del vuelo aerofotogramétrico (Region Valles V) con un…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_vallesv_fase2_30cm_2011"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_vallesv_fase2_30cm_2011)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vallesv_fase2_30cm_2011/metadata.json"
    title: "Metadatos de geonode:vallesv_fase2_30cm_2011 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vallesv_fase2_30cm_2011/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mosaico de fotografias aereas Region Valles V - Fase 2, 2011"
    alt_label:
      - "geonode:vallesv_fase2_30cm_2011"
      - "geodatosbolivia_presidencia_geobolivia_geonode_vallesv_fase2_30cm_2011"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_vallesv_fase2_30cm_2011/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 38203
      sha256: "0025cb380ebc92c55755f721a5eefabd2ddd3ce2b7ffb2bd9d11f34d87f4aa4d"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_vallesv_fase2_30cm_2011/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 396823
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_vallesv_fase2_30cm_2011/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 40150
      sha256: "fc93149424a29a22bb1be0cac8ca86c7decf330262b2cc269c4fa577d24fa8ec"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vallesv_fase2_30cm_2011/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vallesv_fase2_30cm_2011/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vallesv_fase2_30cm_2011/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.424251, -20.170163, -64.44116, -18.402201]
---

# Mosaico de fotografias aereas Region Valles V - Fase 2, 2011

Cobertura de fotografías aéreas de la región de los valles, correspondiente a a las provincias Oropeza, Yamparaez, Zudañes y Azurduy del Departamento de Chuquisaca y Campero del Departamento de Cochabamba, capturadas en el año 2011 por la fase 2 del vuelo aerofotogramétrico (Region Valles V) con una resolución espacial de 30 centímetros. Elaborado por el Servicio Nacional de Aerofotogrametría (SNA), única entidad autorizada para realizar este tipo de trabajo aéreo.

## Ficha técnica

- **Capa original:** `geonode:vallesv_fase2_30cm_2011`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_vallesv_fase2_30cm_2011`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_vallesv_fase2_30cm_2011)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 321
- **Extensión WGS84:** `[-65.424251, -20.170163, -64.44116, -18.402201]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vallesv_fase2_30cm_2011/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_vallesv_fase2_30cm_2011) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_vallesv_fase2_30cm_2011`).
[^metadata]: Metadatos de geonode:vallesv_fase2_30cm_2011 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vallesv_fase2_30cm_2011/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vallesv_fase2_30cm_2011/datapackage.json`).
