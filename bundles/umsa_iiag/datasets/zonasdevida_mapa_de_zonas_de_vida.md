---
type: "Dataset"
title: "zonas_vida2016"
description: "Capa vectorial Zonasdevida:Mapa de Zonas de Vida de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "umsa_iiag"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_umsa_iiag_zonasdevida_mapa_de_zonas_de_vida"
    title: "Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_zonasdevida_mapa_de_zonas_de_vida)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/zonasdevida_mapa_de_zonas_de_vida/metadata.json"
    title: "Metadatos de Zonasdevida:Mapa de Zonas de Vida en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/zonasdevida_mapa_de_zonas_de_vida/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-07T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "zonas_vida2016"
    alt_label:
      - "Zonasdevida:Mapa de Zonas de Vida"
      - "geodatosbolivia_umsa_iiag_zonasdevida_mapa_de_zonas_de_vida"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_zonasdevida_mapa_de_zonas_de_vida/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 14523120
      sha256: "357014456844a3e1ca67d5ab376dae7ff8a3876204ec5c0b37fa22bd86addf2f"
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_zonasdevida_mapa_de_zonas_de_vida/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 51655661
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_zonasdevida_mapa_de_zonas_de_vida/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 6927642
      sha256: "6bd54133ebf2449cf5ce702e570f5edef0bff837f4467cdf6a78bc1f95c6c634"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/umsa_iiag.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/zonasdevida_mapa_de_zonas_de_vida/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/zonasdevida_mapa_de_zonas_de_vida/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/zonasdevida_mapa_de_zonas_de_vida/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.638718, -22.904037, -57.454434, -9.671672]
---

# zonas_vida2016

Capa vectorial Zonasdevida:Mapa de Zonas de Vida de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `Zonasdevida:Mapa de Zonas de Vida`[^metadata]
- **Fuente:** [Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)](../services/umsa_iiag.md)
- **Ítem Archive.org:** [`geodatosbolivia_umsa_iiag_zonasdevida_mapa_de_zonas_de_vida`](https://archive.org/details/geodatosbolivia_umsa_iiag_zonasdevida_mapa_de_zonas_de_vida)[^archive]
- **Fecha de archivado:** `2026-06-07`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2496
- **Extensión WGS84:** `[-69.638718, -22.904037, -57.454434, -9.671672]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/zonasdevida_mapa_de_zonas_de_vida/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_zonasdevida_mapa_de_zonas_de_vida) (`https://archive.org/details/geodatosbolivia_umsa_iiag_zonasdevida_mapa_de_zonas_de_vida`).
[^metadata]: Metadatos de Zonasdevida:Mapa de Zonas de Vida en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/zonasdevida_mapa_de_zonas_de_vida/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/zonasdevida_mapa_de_zonas_de_vida/datapackage.json`).
