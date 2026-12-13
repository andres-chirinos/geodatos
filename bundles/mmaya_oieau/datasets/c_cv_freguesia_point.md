---
type: "Dataset"
title: "CV_AD_freguesia_point"
description: "Capa vectorial c_cv:freguesia_point de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_freguesia_point"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_cv_freguesia_point)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_freguesia_point/metadata.json"
    title: "Metadatos de c_cv:freguesia_point en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_freguesia_point/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "CV_AD_freguesia_point"
    alt_label:
      - "c_cv:freguesia_point"
      - "geodatosbolivia_mmaya_oieau_c_cv_freguesia_point"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_freguesia_point/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4012
      sha256: "3c76874ed5eec5a1f41692fa517b5eb6ecf00788b20bc547a79c1ea42a13228b"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_freguesia_point/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7685
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_freguesia_point/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18927
      sha256: "ce428582286ce27f6f3a0597d38063c9647707f564f04aafe348e95d3cee58b6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_freguesia_point/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_freguesia_point/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_freguesia_point/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-25.275365, 14.84801, -22.74102, 17.182278]
---

# CV_AD_freguesia_point

Capa vectorial c_cv:freguesia_point de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_cv:freguesia_point`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_cv_freguesia_point`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_freguesia_point)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 32
- **Extensión WGS84:** `[-25.275365, 14.84801, -22.74102, 17.182278]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_freguesia_point/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_cv_freguesia_point) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_freguesia_point`).
[^metadata]: Metadatos de c_cv:freguesia_point en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_freguesia_point/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_freguesia_point/datapackage.json`).
