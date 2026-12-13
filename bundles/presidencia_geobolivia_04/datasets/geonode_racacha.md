---
type: "Dataset"
title: "Producción de Racacha en el Departamento de La Paz"
description: "Las áreas de producción de este cultivo se extienden por las zonas de los Yungas del Norte y Valles Cerrados del Departamento. Las zonas de producción con potencial productivo de este cultivo se distribuyen desde los municipios que se ubican al norte y sur-este de la zona de los Yungas del Norte…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_racacha"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_racacha)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_racacha/metadata.json"
    title: "Metadatos de geonode:racacha en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_racacha/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Racacha en el Departamento de La Paz"
    alt_label:
      - "geonode:racacha"
      - "geodatosbolivia_presidencia_geobolivia_geonode_racacha"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_racacha/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 604321
      sha256: "f49d15e33443cf6a15f8f6d07565bd31d4eed7a90e16604f10fe79128b2abcf8"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_racacha/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1447149
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_racacha/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 130745
      sha256: "21adcefcaae7d148eac1cab8b831bc670e39fe8eec28378558f30a64c35cf055"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_racacha/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_racacha/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_racacha/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.211988, -17.375545, -66.732113, -13.950867]
---

# Producción de Racacha en el Departamento de La Paz

Las áreas de producción de este cultivo se extienden por las zonas de los Yungas del Norte y Valles Cerrados del Departamento. Las zonas de producción con potencial productivo de este cultivo se distribuyen desde los municipios que se ubican al norte y sur-este de la zona de los Yungas del Norte. El municipio de Coroico es el mayor productor de este cultivo en el departamento, produce el 53% de racacha en el departamento.

## Ficha técnica

- **Capa original:** `geonode:racacha`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_racacha`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_racacha)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 26
- **Extensión WGS84:** `[-69.211988, -17.375545, -66.732113, -13.950867]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_racacha/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_racacha) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_racacha`).
[^metadata]: Metadatos de geonode:racacha en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_racacha/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_racacha/datapackage.json`).
