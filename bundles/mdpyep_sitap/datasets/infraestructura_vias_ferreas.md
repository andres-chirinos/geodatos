---
type: "Dataset"
title: "Vias_Ferreas"
description: "Capa vectorial infraestructura:Vias_Ferreas de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mdpyep_sitap"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mdpyep_sitap_infraestructura_vias_ferreas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_infraestructura_vias_ferreas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/infraestructura_vias_ferreas/metadata.json"
    title: "Metadatos de infraestructura:Vias_Ferreas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/infraestructura_vias_ferreas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-23T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Vias_Ferreas"
    alt_label:
      - "infraestructura:Vias_Ferreas"
      - "geodatosbolivia_mdpyep_sitap_infraestructura_vias_ferreas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_infraestructura_vias_ferreas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 70308
      sha256: "1d82cfa92ed33bb9efcffc35e2d7089e9769ad204db0bcac1bf442cf46fcd6b1"
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_infraestructura_vias_ferreas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 242557
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_infraestructura_vias_ferreas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 42814
      sha256: "c79b5eeb5c675adfbddf0c8f2e20f79b91a7d02fc27bc6d0836faa66cd15cc7f"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mdpyep_sitap.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/infraestructura_vias_ferreas/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/infraestructura_vias_ferreas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/infraestructura_vias_ferreas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.466812, -22.082996, -57.708393, -16.288176]
---

# Vias_Ferreas

Capa vectorial infraestructura:Vias_Ferreas de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infraestructura:Vias_Ferreas`[^metadata]
- **Fuente:** [Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural](../services/mdpyep_sitap.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdpyep_sitap_infraestructura_vias_ferreas`](https://archive.org/details/geodatosbolivia_mdpyep_sitap_infraestructura_vias_ferreas)[^archive]
- **Fecha de archivado:** `2026-04-23`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 80
- **Extensión WGS84:** `[-69.466812, -22.082996, -57.708393, -16.288176]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/infraestructura_vias_ferreas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_infraestructura_vias_ferreas) (`https://archive.org/details/geodatosbolivia_mdpyep_sitap_infraestructura_vias_ferreas`).
[^metadata]: Metadatos de infraestructura:Vias_Ferreas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/infraestructura_vias_ferreas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/infraestructura_vias_ferreas/datapackage.json`).
