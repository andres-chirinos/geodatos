---
type: "Dataset"
title: "PDC Cuenca Alta del río La Paz - Sistemas de Redes de Distribución de Aguas EPSAS"
description: "El mapa muestra la distribución y ubicación de los sistemas de agua potable por redes de distribución de la Empresa Pública Social de Agua y Saneamiento (EPSAS) 2022. Este plano muestra los sistemas de distribución de agua potable que son siete sistemas: Chuquiaguillo, Achachicala, Pampahasi, El_Al…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_sistemas_epsas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_sistemas_epsas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sistemas_epsas/metadata.json"
    title: "Metadatos de geonode:sistemas_epsas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sistemas_epsas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "PDC Cuenca Alta del río La Paz - Sistemas de Redes de Distribución de Aguas EPSAS"
    alt_label:
      - "geonode:sistemas_epsas"
      - "geodatosbolivia_presidencia_geobolivia_geonode_sistemas_epsas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_sistemas_epsas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 235193
      sha256: "cc851abce8dc74ecca074ab2912afc550fb3008e56a9b4dda69cfc4b6d8d7ea8"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_sistemas_epsas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 466022
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_sistemas_epsas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 86254
      sha256: "3b1e0e16088a2147ab38276959b4feefd20e4a2b34a4103c7e542fa06286cfb2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sistemas_epsas/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sistemas_epsas/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sistemas_epsas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.30202, -16.7123, -67.990067, -16.425018]
---

# PDC Cuenca Alta del río La Paz - Sistemas de Redes de Distribución de Aguas EPSAS

El mapa muestra la distribución y ubicación de los sistemas de agua potable por redes de distribución de la Empresa Pública Social de Agua y Saneamiento (EPSAS) 2022. Este plano muestra los sistemas de distribución de agua potable que son siete sistemas: Chuquiaguillo, Achachicala, Pampahasi, El_Alto, San_Felipe, Tilata y Linea_Oeste. Este dato fue obtenido de su geoportal del Ministerio de Medio Ambiente y Agua en fecha septiembre del 2022.

## Ficha técnica

- **Capa original:** `geonode:sistemas_epsas`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_sistemas_epsas`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_sistemas_epsas)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 7
- **Extensión WGS84:** `[-68.30202, -16.7123, -67.990067, -16.425018]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sistemas_epsas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_sistemas_epsas) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_sistemas_epsas`).
[^metadata]: Metadatos de geonode:sistemas_epsas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sistemas_epsas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sistemas_epsas/datapackage.json`).
