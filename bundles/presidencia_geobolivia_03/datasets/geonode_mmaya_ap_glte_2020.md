---
type: "Dataset"
title: "Área Natural de Manejo Integrado de los Grandes Lagos Tectónicos de Exaltación - Gestión 2020"
description: "Información geográfica del Área Natural de Manejo Integrado de los Grandes Lagos Tectónicos de Exaltación de la gestión 2020; el cual es un gran centro de agrobiodiversidad, ubicado en un clima muy cálido y húmedo de la amazonía boliviana, forman parte del complejo arqueológico correspondiente a la…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ap_glte_2020"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ap_glte_2020)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_ap_glte_2020/metadata.json"
    title: "Metadatos de geonode:mmaya_ap_glte_2020 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_ap_glte_2020/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área Natural de Manejo Integrado de los Grandes Lagos Tectónicos de Exaltación - Gestión 2020"
    alt_label:
      - "geonode:mmaya_ap_glte_2020"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ap_glte_2020"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ap_glte_2020/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 505644
      sha256: "18c76f8cd00f28ffbf5517990afbb4d5c19331ca6b2c9601739a667502a9a50e"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ap_glte_2020/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1126457
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ap_glte_2020/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 61205
      sha256: "639d8e75503b62bd73c710effee2816dca752168e2a2b348c1bf3c126444c231"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_ap_glte_2020/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_ap_glte_2020/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_ap_glte_2020/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.204943, -13.333338, -65.045197, -12.571192]
---

# Área Natural de Manejo Integrado de los Grandes Lagos Tectónicos de Exaltación - Gestión 2020

Información geográfica del Área Natural de Manejo Integrado de los Grandes Lagos Tectónicos de Exaltación de la gestión 2020; el cual es un gran centro de agrobiodiversidad, ubicado en un clima muy cálido y húmedo de la amazonía boliviana, forman parte del complejo arqueológico correspondiente a las grandes culturas hidráulicas precolombinas de la sabana beniana, incluye los lagos naturales más extensos de toda la cuenca amazónica con morfología cambiante, es aún visible principalmente desde el aire. Datos proporcionados por la Dirección General de Biodiversidad y Áreas Protegidas del Ministerio de Medio Ambiente y Agua.

## Ficha técnica

- **Capa original:** `geonode:mmaya_ap_glte_2020`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ap_glte_2020`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ap_glte_2020)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-66.204943, -13.333338, -65.045197, -12.571192]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_ap_glte_2020/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ap_glte_2020) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ap_glte_2020`).
[^metadata]: Metadatos de geonode:mmaya_ap_glte_2020 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_ap_glte_2020/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_ap_glte_2020/datapackage.json`).
