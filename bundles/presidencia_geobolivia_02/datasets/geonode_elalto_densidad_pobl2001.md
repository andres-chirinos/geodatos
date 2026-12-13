---
type: "Dataset"
title: "Mapa Densidad Poblacional Censo 2001 por Zona Censal del Municipio El Alto 2015"
description: "La información geográfica muestra la ubicación y las características de la Densidad Poblacional Censo 2001 por zona censal del Municipio de El Alto, con sistema de referencia WGS 84, proyección UTM Zona 19 Sur a escala 1:1000. Obtenida a través de relevamiento de campo. Información proporcionada de…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_densidad_pobl2001"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_elalto_densidad_pobl2001)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_densidad_pobl2001/metadata.json"
    title: "Metadatos de geonode:elalto_densidad_pobl2001 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_densidad_pobl2001/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa Densidad Poblacional Censo 2001 por Zona Censal del Municipio El Alto 2015"
    alt_label:
      - "geonode:elalto_densidad_pobl2001"
      - "geodatosbolivia_presidencia_geobolivia_geonode_elalto_densidad_pobl2001"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_densidad_pobl2001/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 50834
      sha256: "d9ce0c3b8d5aad6e6111882cfa7f833d2521350011ed63fd61f48d331e0a1965"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_densidad_pobl2001/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 189536
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_densidad_pobl2001/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 101333
      sha256: "821d3091ec9d4fd58cb2c30ad2833ba70e4c4095d06b1678cbcd190382669975"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_densidad_pobl2001/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_densidad_pobl2001/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_densidad_pobl2001/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.290609, -16.634367, -68.145154, -16.447681]
---

# Mapa Densidad Poblacional Censo 2001 por Zona Censal del Municipio El Alto 2015

La información geográfica muestra la ubicación y las características de la Densidad Poblacional Censo 2001 por zona censal del Municipio de El Alto, con sistema de referencia WGS 84, proyección UTM Zona 19 Sur a escala 1:1000. Obtenida a través de relevamiento de campo. Información proporcionada del Atlas Geográfico del Municipio de El Alto gestión 2015.

## Ficha técnica

- **Capa original:** `geonode:elalto_densidad_pobl2001`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_elalto_densidad_pobl2001`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_densidad_pobl2001)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 195
- **Extensión WGS84:** `[-68.290609, -16.634367, -68.145154, -16.447681]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_densidad_pobl2001/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_elalto_densidad_pobl2001) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_densidad_pobl2001`).
[^metadata]: Metadatos de geonode:elalto_densidad_pobl2001 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_densidad_pobl2001/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_densidad_pobl2001/datapackage.json`).
