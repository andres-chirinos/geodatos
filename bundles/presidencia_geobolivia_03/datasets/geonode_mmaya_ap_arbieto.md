---
type: "Dataset"
title: "Área Natural de Manejo Integrado (ANMI) - GAM Arbieto"
description: "Información geográfica de las Áreas Naturales de Manejo Integrado \"Bosque Encantado\", creado mediante la Ordenanza Municipal No. 031/2006 del 04 de septiembre de 2006, ubicado en el municipio Arbieto del departamento de Cochabamba de los siguientes predios: 1. Área Natural de Manejo Integrado, para…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ap_arbieto"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ap_arbieto)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_ap_arbieto/metadata.json"
    title: "Metadatos de geonode:mmaya_ap_arbieto en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_ap_arbieto/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área Natural de Manejo Integrado (ANMI) - GAM Arbieto"
    alt_label:
      - "geonode:mmaya_ap_arbieto"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ap_arbieto"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ap_arbieto/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 27236
      sha256: "0b0e61511c62f1948dc4c8af62a73746f5e2d624f18478abffeb2eb95ace94d1"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ap_arbieto/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 86416
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ap_arbieto/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 30401
      sha256: "546d1b69a68aa8aa801ad8bd2782a0de5638255f38551b774234e924d8afb607"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_ap_arbieto/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_ap_arbieto/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_ap_arbieto/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.082238, -17.604546, -65.958626, -17.487217]
---

# Área Natural de Manejo Integrado (ANMI) - GAM Arbieto

Información geográfica de las Áreas Naturales de Manejo Integrado "Bosque Encantado", creado mediante la Ordenanza Municipal No. 031/2006 del 04 de septiembre de 2006, ubicado en el municipio Arbieto del departamento de Cochabamba de los siguientes predios: 1. Área Natural de Manejo Integrado, para la reforestación y regeneración de flora nativa, propiedad de la OTB Takcoloma. 2. Área Natural de Manejo Integrado Kaluyo. 3. Área Natural de Manejo Integrado Bosque de Algarrobos de Tiataco. 4. Área Natural de Manejo Integrado, Patrimonio Arqueológico Precolombino Ruinas de Aranjuez. 5. Área Natural de Manejo Integrado "Bosque Encantado".

## Ficha técnica

- **Capa original:** `geonode:mmaya_ap_arbieto`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ap_arbieto`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ap_arbieto)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 20
- **Extensión WGS84:** `[-66.082238, -17.604546, -65.958626, -17.487217]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_ap_arbieto/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ap_arbieto) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ap_arbieto`).
[^metadata]: Metadatos de geonode:mmaya_ap_arbieto en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_ap_arbieto/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_ap_arbieto/datapackage.json`).
