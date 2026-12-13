---
type: "Dataset"
title: "mapaDeDesertificacionDe1996"
description: "Capa vectorial Riesgos:Mapa de Desertificacion de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_umsa_iiag_riesgos_mapa_de_desertificacion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_riesgos_mapa_de_desertificacion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/riesgos_mapa_de_desertificacion/metadata.json"
    title: "Metadatos de Riesgos:Mapa de Desertificacion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/riesgos_mapa_de_desertificacion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-07T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "mapaDeDesertificacionDe1996"
    alt_label:
      - "Riesgos:Mapa de Desertificacion"
      - "geodatosbolivia_umsa_iiag_riesgos_mapa_de_desertificacion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_riesgos_mapa_de_desertificacion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 337637
      sha256: "13031912daad7c6753c5da6f02000f3d879b31b94a6144eb98bc827cd6a797e8"
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_riesgos_mapa_de_desertificacion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1020031
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_riesgos_mapa_de_desertificacion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 176005
      sha256: "a3d99acaeb9ab75b47bc110c906b2e21ec64f16ae085a7742651de4779a2e575"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/riesgos_mapa_de_desertificacion/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/riesgos_mapa_de_desertificacion/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/riesgos_mapa_de_desertificacion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-70.040303, -22.91797, -57.697823, -14.236492]
---

# mapaDeDesertificacionDe1996

Capa vectorial Riesgos:Mapa de Desertificacion de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `Riesgos:Mapa de Desertificacion`[^metadata]
- **Fuente:** [Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)](../services/umsa_iiag.md)
- **Ítem Archive.org:** [`geodatosbolivia_umsa_iiag_riesgos_mapa_de_desertificacion`](https://archive.org/details/geodatosbolivia_umsa_iiag_riesgos_mapa_de_desertificacion)[^archive]
- **Fecha de archivado:** `2026-06-07`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 121
- **Extensión WGS84:** `[-70.040303, -22.91797, -57.697823, -14.236492]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/riesgos_mapa_de_desertificacion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_riesgos_mapa_de_desertificacion) (`https://archive.org/details/geodatosbolivia_umsa_iiag_riesgos_mapa_de_desertificacion`).
[^metadata]: Metadatos de Riesgos:Mapa de Desertificacion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/riesgos_mapa_de_desertificacion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/riesgos_mapa_de_desertificacion/datapackage.json`).
