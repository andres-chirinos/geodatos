---
type: "Dataset"
title: "Producción de Tomate en el Departamento de La Paz"
description: "Las áreas de producción de este cultivo se extienden por las 5 zonas agroproductivas del Departamento.Las zonas de producción con potencial productivo de este cultivo se distribuyen desde los municipios que se ubican al sur-este y municipios ubicados al nor-este de la zona de los Valle Cerrados.…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_tomate"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_tomate)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tomate/metadata.json"
    title: "Metadatos de geonode:tomate en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tomate/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Tomate en el Departamento de La Paz"
    alt_label:
      - "geonode:tomate"
      - "geodatosbolivia_presidencia_geobolivia_geonode_tomate"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_tomate/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1050981
      sha256: "c5baad5a5aa712f0b34f649bc0f13437d7f0950bb13400ae3a59dd587fb59ee6"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_tomate/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2637160
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_tomate/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 168112
      sha256: "3a43c50d6f1cbcc2404abb55af80d9530e2ff657011b58986586a39c8965c734"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tomate/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tomate/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tomate/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.341008, -18.046856, -66.732113, -11.849681]
---

# Producción de Tomate en el Departamento de La Paz

Las áreas de producción de este cultivo se extienden por las 5 zonas agroproductivas del Departamento.Las zonas de producción con potencial productivo de este cultivo se distribuyen desde los municipios que se ubican al sur-este y municipios ubicados al nor-este de la zona de los Valle Cerrados. Existen también municipios con potencial productivo en la zona de los Yungas del Norte ubicados al centro y al sur-este. En los municipios de Sapahaqui y Luribay esta el 52% de la producción departamental de tomate, son ambos municipios los mas representativos en la producción de este cultivo.

## Ficha técnica

- **Capa original:** `geonode:tomate`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_tomate`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_tomate)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 54
- **Extensión WGS84:** `[-69.341008, -18.046856, -66.732113, -11.849681]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tomate/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_tomate) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_tomate`).
[^metadata]: Metadatos de geonode:tomate en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tomate/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tomate/datapackage.json`).
