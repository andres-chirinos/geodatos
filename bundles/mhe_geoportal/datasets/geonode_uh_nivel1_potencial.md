---
type: "Dataset"
title: "UH_Nivel1_Potencial"
description: "Capa vectorial geonode:UH_Nivel1_Potencial de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mhe_geoportal"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_uh_nivel1_potencial"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_uh_nivel1_potencial)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_uh_nivel1_potencial/metadata.json"
    title: "Metadatos de geonode:UH_Nivel1_Potencial en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_uh_nivel1_potencial/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "UH_Nivel1_Potencial"
    alt_label:
      - "geonode:UH_Nivel1_Potencial"
      - "geodatosbolivia_mhe_geoportal_geonode_uh_nivel1_potencial"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_uh_nivel1_potencial/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2639047
      sha256: "7d4042e9ec6c27f18c1d647709299dbca9af5762da3bfff2712e5be8d3511a8b"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_uh_nivel1_potencial/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8347304
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_uh_nivel1_potencial/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 324569
      sha256: "ae188374bc9034dcaf9ba79a7d3c0727fcec77af9fb1c80b6ed429ccba91c4f1"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mhe_geoportal.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_uh_nivel1_potencial/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_uh_nivel1_potencial/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_uh_nivel1_potencial/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644412, -22.906219, -57.454433, -9.669631]
---

# UH_Nivel1_Potencial

Capa vectorial geonode:UH_Nivel1_Potencial de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:UH_Nivel1_Potencial`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_uh_nivel1_potencial`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_uh_nivel1_potencial)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-69.644412, -22.906219, -57.454433, -9.669631]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_uh_nivel1_potencial/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_uh_nivel1_potencial) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_uh_nivel1_potencial`).
[^metadata]: Metadatos de geonode:UH_Nivel1_Potencial en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_uh_nivel1_potencial/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_uh_nivel1_potencial/datapackage.json`).
