---
type: "Dataset"
title: "CV_AD_freguesia_polygon"
description: "Capa vectorial c_cv:freguesia_polygon de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_freguesia_polygon"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_cv_freguesia_polygon)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_freguesia_polygon/metadata.json"
    title: "Metadatos de c_cv:freguesia_polygon en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_freguesia_polygon/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "CV_AD_freguesia_polygon"
    alt_label:
      - "c_cv:freguesia_polygon"
      - "geodatosbolivia_mmaya_oieau_c_cv_freguesia_polygon"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_freguesia_polygon/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3760949
      sha256: "6267e656c750cae70e0e385fde26770d171e229e8aafd84d798b56d6c6cf4f06"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_freguesia_polygon/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8918069
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_freguesia_polygon/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 250153
      sha256: "cae4654fd322b64824df12ad0b9b2da66abc731be06254d234f2763cfa3adc5a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_freguesia_polygon/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_freguesia_polygon/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_freguesia_polygon/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-25.361188, 14.802617, -22.657562, 17.205161]
---

# CV_AD_freguesia_polygon

Capa vectorial c_cv:freguesia_polygon de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_cv:freguesia_polygon`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_cv_freguesia_polygon`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_freguesia_polygon)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 32
- **Extensión WGS84:** `[-25.361188, 14.802617, -22.657562, 17.205161]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_freguesia_polygon/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_cv_freguesia_polygon) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_freguesia_polygon`).
[^metadata]: Metadatos de c_cv:freguesia_polygon en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_freguesia_polygon/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_freguesia_polygon/datapackage.json`).
