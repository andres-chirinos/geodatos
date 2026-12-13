---
type: "Dataset"
title: "Área Natural de Manejo Integrado Municipal Pampa Tholar de las Vicuñas - GAM Villazón"
description: "Información Geográfica del Área Natural de Manejo Integrado Municipal Pampa Tholar de las Vicuñas, creada a través de la Ley Autonómica Municipal Nº 81/2018 de fecha 23 de enero de 2018. El territorio comprendido por dos polígonos, que se encuentran ubicados en los sistemas de Vida del municipio de…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_area_protegida_area_protegida"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_area_protegida_area_protegida)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_area_protegida_area_protegida/metadata.json"
    title: "Metadatos de geonode:area_protegida__area_protegida en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_area_protegida_area_protegida/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área Natural de Manejo Integrado Municipal Pampa Tholar de las Vicuñas - GAM Villazón"
    alt_label:
      - "geonode:area_protegida__area_protegida"
      - "geodatosbolivia_presidencia_geobolivia_geonode_area_protegida_area_protegida"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_area_protegida_area_protegida/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9409
      sha256: "2bdcae5a10534445728627e0538986a0eb0065d262ae1ba87a53c7b8578ef77d"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_area_protegida_area_protegida/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 13469
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_area_protegida_area_protegida/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21547
      sha256: "e448a28b2ece7cc984cffcf09244c448c27b4a8976640d0212a73348f7e49ffe"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_area_protegida_area_protegida/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_area_protegida_area_protegida/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_area_protegida_area_protegida/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.130722, -22.095275, -65.176045, -21.760021]
---

# Área Natural de Manejo Integrado Municipal Pampa Tholar de las Vicuñas - GAM Villazón

Información Geográfica del Área Natural de Manejo Integrado Municipal Pampa Tholar de las Vicuñas, creada a través de la Ley Autonómica Municipal Nº 81/2018 de fecha 23 de enero de 2018. El territorio comprendido por dos polígonos, que se encuentran ubicados en los sistemas de Vida del municipio de Villazón del departamento de Potosí.

## Ficha técnica

- **Capa original:** `geonode:area_protegida__area_protegida`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_area_protegida_area_protegida`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_area_protegida_area_protegida)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-66.130722, -22.095275, -65.176045, -21.760021]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_area_protegida_area_protegida/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_area_protegida_area_protegida) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_area_protegida_area_protegida`).
[^metadata]: Metadatos de geonode:area_protegida__area_protegida en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_area_protegida_area_protegida/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_area_protegida_area_protegida/datapackage.json`).
