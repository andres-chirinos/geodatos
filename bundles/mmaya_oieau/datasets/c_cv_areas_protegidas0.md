---
type: "Dataset"
title: "CV_AD_areas_protegidas0"
description: "Capa vectorial c_cv:areas_protegidas0 de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mmaya_oieau"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_areas_protegidas0"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_cv_areas_protegidas0)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_areas_protegidas0/metadata.json"
    title: "Metadatos de c_cv:areas_protegidas0 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_areas_protegidas0/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "CV_AD_areas_protegidas0"
    alt_label:
      - "c_cv:areas_protegidas0"
      - "geodatosbolivia_mmaya_oieau_c_cv_areas_protegidas0"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_areas_protegidas0/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 21922
      sha256: "c28e2d02536abc4e949697ca3f74f05a546722cc88a894f02cd4c0f3ce1175e3"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_areas_protegidas0/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 48676
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_areas_protegidas0/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20296
      sha256: "123c162d79c826e416c338543f1c8139e846dd9ea85b00aadcdcaffe07f9c244"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mmaya_oieau.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_areas_protegidas0/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_areas_protegidas0/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_areas_protegidas0/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-24.938629, 16.855166, -24.919648, 16.880125]
---

# CV_AD_areas_protegidas0

Capa vectorial c_cv:areas_protegidas0 de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_cv:areas_protegidas0`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_cv_areas_protegidas0`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_areas_protegidas0)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-24.938629, 16.855166, -24.919648, 16.880125]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_areas_protegidas0/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_cv_areas_protegidas0) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_areas_protegidas0`).
[^metadata]: Metadatos de c_cv:areas_protegidas0 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_areas_protegidas0/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_areas_protegidas0/datapackage.json`).
