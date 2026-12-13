---
type: "Dataset"
title: "Cuencas_de_Trabajo"
description: "Capa vectorial geonode:Cuencas_de_Trabajo de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_cuencas_de_trabajo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_cuencas_de_trabajo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_cuencas_de_trabajo/metadata.json"
    title: "Metadatos de geonode:Cuencas_de_Trabajo en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_cuencas_de_trabajo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cuencas_de_Trabajo"
    alt_label:
      - "geonode:Cuencas_de_Trabajo"
      - "geodatosbolivia_mhe_geoportal_geonode_cuencas_de_trabajo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_cuencas_de_trabajo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7577754
      sha256: "2537bbb26a0be80e81d087b16001ee23343f45dea850416724ca9b0cca3b6f08"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_cuencas_de_trabajo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 23422739
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_cuencas_de_trabajo/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1097262
      sha256: "2e13c34e3736d2798089bf9158085880e94db93d3ba6048aacc2a7527fd0be6f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_cuencas_de_trabajo/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_cuencas_de_trabajo/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_cuencas_de_trabajo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644412, -22.906219, -57.454433, -9.669631]
---

# Cuencas_de_Trabajo

Capa vectorial geonode:Cuencas_de_Trabajo de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Cuencas_de_Trabajo`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_cuencas_de_trabajo`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_cuencas_de_trabajo)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 17
- **Extensión WGS84:** `[-69.644412, -22.906219, -57.454433, -9.669631]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_cuencas_de_trabajo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_cuencas_de_trabajo) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_cuencas_de_trabajo`).
[^metadata]: Metadatos de geonode:Cuencas_de_Trabajo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_cuencas_de_trabajo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_cuencas_de_trabajo/datapackage.json`).
